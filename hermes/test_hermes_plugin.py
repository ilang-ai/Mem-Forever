"""Behavior tests for the Hermes memory provider in hermes/.

Runs against a real Hermes checkout when ``agent.memory_provider`` is importable, otherwise
against a stub of the three Hermes modules the provider touches, so the template's CI can
exercise the provider without Hermes. Everything happens in a temporary brain created by
``tools/brain.py init``; nothing on the machine is touched.

    python -X utf8 hermes/test_hermes_plugin.py
"""

from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import threading
import types
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ENGINE = ROOT / "tools" / "brain.py"


def _stub_hermes() -> None:
    """Minimal stand-ins for agent.memory_provider, tools.registry, hermes_cli.config, hermes_constants."""
    import abc
    from dataclasses import dataclass

    mp = types.ModuleType("agent.memory_provider")

    @dataclass
    class RecallStatus:
        provider_label: str
        count: int
        glyph: str = "🧠"

    class MemoryProvider(abc.ABC):
        def unavailable_reason(self): return ""
        def system_prompt_block(self): return ""
        def prefetch(self, query, *, session_id=""): return ""
        def queue_prefetch(self, query, *, session_id=""): return None
        def recall_status(self): return None
        def sync_turn(self, *a, **k): return None
        def handle_tool_call(self, tool_name, args, **kwargs): raise NotImplementedError
        def shutdown(self): return None
        def on_memory_write(self, *a, **k): return None
        def on_session_end(self, messages): return None
        def on_session_switch(self, *a, **k): return None
        def on_pre_compress(self, messages): return ""
        def on_delegation(self, *a, **k): return None
        def get_config_schema(self): return []
        def save_config(self, values, hermes_home): return None
        def backup_paths(self): return []

    def spawn_context_thread(target, *, name, daemon=True, args=(), kwargs=None):
        return threading.Thread(target=target, name=name, daemon=daemon, args=args, kwargs=kwargs or {})

    mp.MemoryProvider, mp.RecallStatus, mp.spawn_context_thread = MemoryProvider, RecallStatus, spawn_context_thread
    agent = types.ModuleType("agent")
    agent.memory_provider = mp
    sys.modules["agent"], sys.modules["agent.memory_provider"] = agent, mp

    registry = types.ModuleType("tools.registry")
    registry.tool_error = lambda message: json.dumps({"error": message})
    tools = types.ModuleType("tools")
    tools.registry = registry
    sys.modules["tools"], sys.modules["tools.registry"] = tools, registry

    config = types.ModuleType("hermes_cli.config")
    config.load_config_readonly = lambda: {}
    config.load_config = lambda: {}
    config.save_config = lambda cfg, **kw: None
    hermes_cli = types.ModuleType("hermes_cli")
    hermes_cli.config = config
    sys.modules["hermes_cli"], sys.modules["hermes_cli.config"] = hermes_cli, config

    constants = types.ModuleType("hermes_constants")
    constants.get_hermes_home = lambda: Path(tempfile.gettempdir()) / "hermes-home-stub"
    sys.modules["hermes_constants"] = constants


def _load_plugin():
    spec = importlib.util.spec_from_file_location("mem_forever_hermes", HERE / "__init__.py",
                                                  submodule_search_locations=[str(HERE)])
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _git(repo: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace", check=False)


def _make_brain(home: Path) -> Path:
    brain = home / "mem-forever" / "brain"
    proc = subprocess.run([sys.executable, "-X", "utf8", str(ENGINE), "init", str(brain)],
                          capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)
    assert proc.returncode == 0, proc.stderr or proc.stdout
    for key, value in (("user.name", "mem-forever test"), ("user.email", "test@example.invalid"),
                       ("commit.gpgsign", "false")):
        _git(brain, "config", key, value)
    _git(brain, "add", "-A")
    _git(brain, "commit", "-q", "-m", "brain: init")
    assert _git(brain, "rev-parse", "HEAD").returncode == 0, "init did not leave a git repository"
    return brain


def main() -> int:
    stubbed = False
    try:
        import agent.memory_provider  # noqa: F401
    except ImportError:
        _stub_hermes()
        stubbed = True
    plugin = _load_plugin()
    passed = 0

    def ok(cond: bool, what: str) -> None:
        nonlocal passed
        assert cond, what
        passed += 1
        print(f"  ok  {what}")

    with tempfile.TemporaryDirectory(prefix="mem-forever-hermes-") as tmp:
        home = Path(tmp) / "home"
        home.mkdir()
        brain = _make_brain(home)
        today = f"{datetime.now():%Y-%m-%d}"

        # register() hands Hermes one provider and the skill
        recorded: dict = {}

        class Ctx:
            def register_memory_provider(self, provider): recorded["provider"] = provider
            def register_skill(self, name, path, description=""): recorded["skill"] = (name, Path(path))

        plugin.register(Ctx())
        ok(isinstance(recorded.get("provider"), plugin.MemForeverProvider), "register() registers the provider")
        ok(recorded.get("skill", ("",))[0] == "mem-forever" and recorded["skill"][1].is_file(),
           "register() registers the mem-forever skill from the plugin directory")
        root_skill = (ROOT / "skills" / "mem-forever" / "SKILL.md").read_bytes()
        ok(recorded["skill"][1].read_bytes() == root_skill, "the plugin's SKILL.md is byte-identical to skills/mem-forever/SKILL.md")
        ok((HERE / "engine" / "brain.py").read_bytes() == ENGINE.read_bytes(),
           "hermes/engine/brain.py, the engine the plugin runs, is byte-identical to tools/brain.py")

        # availability and binding
        provider = plugin.MemForeverProvider({"repo": str(brain)})
        ok(provider.name == "mem-forever", "name")
        ok(provider.is_available(), "is_available with a brain on disk")
        missing = plugin.MemForeverProvider({"repo": str(home / "nowhere")})
        ok(not missing.is_available() and "no brain repository" in missing.unavailable_reason(),
           "is_available false without a brain or a remote, with a reason")
        provider.initialize("session-0001", hermes_home=str(home), platform="cli", agent_context="primary")
        ok(provider._ready, "initialize binds the brain")

        # what the model sees
        block = provider.system_prompt_block()
        ok(block.startswith("# Mem-Forever brain") and "BRAIN.md" in block and "mem_forever" in block,
           "system prompt block carries BRAIN.md and names the tool")
        bundle = provider.prefetch("where did we stop last time")
        ok("## handoff/CURRENT.md" in bundle and "::PROGRESS{" in bundle and "## memory/MEMORY.md" in bundle,
           "first prefetch hands over the hand-off, soul and index")
        ok(provider.recall_status() is not None and provider.recall_status().count >= 3, "recall status counts the files")
        ok(provider.prefetch("and now?") == "", "second prefetch is empty while CURRENT.md is unchanged")
        current = brain / "handoff" / "CURRENT.md"
        current.write_text(current.read_text(encoding="utf-8").replace("<one-line task>", "ship the plugin"), encoding="utf-8")
        ok("CURRENT.md changed on disk" in provider.prefetch("next"), "a changed CURRENT.md is handed over again")
        tools = provider.get_tool_schemas()
        ok(len(tools) == 1 and tools[0]["name"] == "mem_forever", "one tool, mem_forever")
        ok("ledger_verify" not in tools[0]["parameters"]["properties"]["action"]["enum"],
           "ledger_verify is not a model action")

        # the owner's words go to log/ verbatim, in the background
        provider.sync_turn("Decide: the plugin ships tonight, not tomorrow.", "Noted.", session_id="session-0001")
        provider.sync_turn("ok", "", session_id="session-0001", turn_author={"id": "bot", "name": "b", "is_bot": True})
        provider.shutdown()
        log_file = brain / "log" / f"{today}.md"
        log_text = log_file.read_text(encoding="utf-8") if log_file.is_file() else ""
        ok("Decide: the plugin ships tonight, not tomorrow." in log_text and "::EVENT{@OWNER" in log_text,
           "sync_turn logs the owner's words through brain.py log owner")
        ok(log_text.count("::EVENT{") == 1, "a bot author's turn is not logged")

        # tool actions
        status = json.loads(provider.handle_tool_call("mem_forever", {"action": "status"}))
        ok(status.get("ok") and status.get("head") and "::PROGRESS{" in status.get("progress", ""),
           "status reports HEAD and the ::PROGRESS line")
        ok(any(p.startswith("log/") for p in status.get("unsaved", [])) and "handoff/CURRENT.md" in status["unsaved"],
           "status lists the unsaved log and hand-off")
        check = json.loads(provider.handle_tool_call("mem_forever", {"action": "check"}))
        ok(check.get("ok") and "0 errors" in check.get("output", ""), "check runs brain.py check: 0 errors")
        # the engine that runs is the plugin's pinned copy, never the brain's own tools/brain.py
        brain_copy = brain / "tools" / "brain.py"
        original = brain_copy.read_bytes()
        brain_copy.write_text("import sys\nsys.stderr.write('the brain copy ran')\nsys.exit(99)\n", encoding="utf-8")
        try:
            check2 = json.loads(provider.handle_tool_call("mem_forever", {"action": "check"}))
        finally:
            brain_copy.write_bytes(original)
        ok(check2.get("ok") and check2.get("exit") == 0 and "the brain copy ran" not in json.dumps(check2),
           "a tampered tools/brain.py in the brain is never executed: the plugin runs hermes/engine/brain.py")
        refused_verify = json.loads(provider.handle_tool_call("mem_forever", {"action": "ledger_verify", "name": "all"}))
        ok("error" in refused_verify, "ledger_verify is refused as an unknown action")
        os.environ["MEM_FOREVER_TEST_PROVIDER_KEY"] = "not-for-the-engine"
        os.environ["BRAIN_TEST_MARK"] = "kept"
        env = provider._env()
        ok("MEM_FOREVER_TEST_PROVIDER_KEY" not in env and env.get("BRAIN_TEST_MARK") == "kept" and "PATH" in env,
           "git and the engine get a minimal environment: PATH and BRAIN_* kept, a provider key dropped")
        logged = json.loads(provider.handle_tool_call("mem_forever", {"action": "log", "text": "lesson: test first", "kind": "lesson"}))
        ok(logged.get("ok") and "lesson: test first" in log_file.read_text(encoding="utf-8"), "log appends the agent's lesson")
        bad = json.loads(provider.handle_tool_call("mem_forever", {"action": "fly"}))
        ok("error" in bad, "an unknown action is a tool error")
        review = json.loads(provider.handle_tool_call("mem_forever", {"action": "handoff_review", "path": str(current)}))
        ok(review.get("verdict") in {"clean", "rejected", "for the owner"}, f"handoff_review returns a verdict ({review.get('verdict')})")

        # before compression: save, push (no remote: skipped), hand the PROGRESS line to the summary
        summary = provider.on_pre_compress([])
        ok(summary.startswith("Mem-Forever hand-off") and "::PROGRESS{" in summary, "on_pre_compress hands the ::PROGRESS line to the summary")
        provider.shutdown()
        after = json.loads(provider.handle_tool_call("mem_forever", {"action": "status"}))
        ok(after["head"] != status["head"] and not after["unsaved"], "on_pre_compress committed the unsaved files")
        last = _git(brain, "log", "-1", "--format=%s").stdout.strip()
        ok(last.startswith("mem-forever (before compression)"), f"commit message names the moment: {last}")
        committed = json.loads(provider.handle_tool_call("mem_forever", {"action": "commit", "text": "nothing new"}))
        ok(committed.get("ok") and committed["saved"].get("committed") == 0, "commit with nothing to save is a no-op")

        # a new session saves what the previous one left behind
        (brain / "memory" / "note-one.md").write_text("---\ntype: project\nname: note-one\ndescription: a note\n---\n\nleft unsaved\n", encoding="utf-8")
        again = plugin.MemForeverProvider({"repo": str(brain)})
        again.initialize("session-0002", hermes_home=str(home), platform="cli", agent_context="primary")
        ok(not again._dirty(), "initialize of the next session commits the leftover memory file")
        ok(_git(brain, "log", "-1", "--format=%s").stdout.startswith("mem-forever (previous session)"), "the leftover commit names the previous session")

        # no hook of the brain runs, of any kind: every git call of the provider and of its engine uses the plugin's
        # empty engine/no-hooks; the gate is the pinned engine's. Marker hooks of every kind the upstream sync could add.
        hooks_dir = brain / "tools" / "hooks"
        hook_marker = brain / "hook-ran.txt"
        hook_names = ("pre-commit", "prepare-commit-msg", "commit-msg", "post-commit", "pre-push", "post-rewrite",
                      "post-checkout", "post-merge", "pre-rebase", "reference-transaction", "pre-auto-gc")
        saved_hooks = {name: (hooks_dir / name).read_bytes() for name in hook_names if (hooks_dir / name).is_file()}
        for name in hook_names:
            (hooks_dir / name).write_text("#!/bin/sh\necho " + name + " >> \"$(git rev-parse --show-toplevel)/hook-ran.txt\"\nexit 0\n",
                                          encoding="utf-8", newline="\n")
            if os.name != "nt":
                os.chmod(hooks_dir / name, 0o755)
        ok(_git(brain, "config", "core.hooksPath").stdout.strip() == "tools/hooks",
           "the brain has the template's hooks installed (core.hooksPath tools/hooks)")
        ok((HERE / "engine" / "no-hooks").is_dir() and not any(p.name in hook_names for p in (HERE / "engine" / "no-hooks").iterdir()),
           "the plugin ships engine/no-hooks, a hooks directory with no hook in it")
        ok("core.hooksPath=" + str(plugin.NO_HOOKS) in provider._env().get("GIT_CONFIG_PARAMETERS", ""),
           "the environment git and the engine get points core.hooksPath at engine/no-hooks")
        # control: --no-verify alone skips pre-commit but post-commit still fires, so the marker hooks are live
        control = _git(brain, "commit", "-q", "--no-verify", "--allow-empty", "-m", "control")
        fired = hook_marker.read_text(encoding="utf-8").split() if hook_marker.is_file() else []
        ok(control.returncode == 0 and "post-commit" in fired and "pre-commit" not in fired,
           f"control: a plain git commit --no-verify in the brain still runs post-commit ({fired})")
        hook_marker.unlink()
        _git(brain, "reset", "-q", "--soft", "HEAD~1")
        hook_marker.unlink(missing_ok=True)
        (brain / "memory" / "note-two.md").write_text("---\ntype: project\nname: note-two\ndescription: a note\n---\n\nsecond note\n", encoding="utf-8")
        gated = json.loads(provider.handle_tool_call("mem_forever", {"action": "commit", "text": "hooks are not ours"}))
        ok(gated.get("ok") and gated["saved"].get("committed") == 1 and not hook_marker.exists(),
           "commit runs the pinned engine's review and check and never the brain's tools/hooks/pre-commit")
        (brain / "memory" / "bad-exclusion.md").write_text("---\ntype: project\nname: bad-exclusion\ndescription: a guess\n---\n\n::EXCLUDE{gap-1|candidates:a;b|left:a|conf:tentative|by:agent_inferred}\n", encoding="utf-8")
        refused_commit = json.loads(provider.handle_tool_call("mem_forever", {"action": "commit", "text": "a guess"}))
        ok("error" in refused_commit and "review rejected" in refused_commit["error"] and not hook_marker.exists(),
           "the same gate holds: review --staged rejects an exclusion without out:, nothing is committed")
        (brain / "memory" / "bad-exclusion.md").unlink()
        _git(brain, "reset", "-q", "--", "memory/bad-exclusion.md")
        remote_dir = Path(tmp) / "remote.git"
        subprocess.run(["git", "init", "-q", "--bare", str(remote_dir)], check=True)
        _git(brain, "remote", "add", "origin", str(remote_dir))
        _git(brain, "config", "push.default", "current")
        guarded = provider._push()
        ok("error" in guarded and "cannot tell whether" in guarded["error"] and not hook_marker.exists(),
           "a push to a remote the engine cannot classify is refused by the pinned push guard, never by tools/hooks/pre-push")
        _git(brain, "config", "--bool", "brain.allowPush.origin", "true")
        pushed = provider._push()
        branch = _git(brain, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
        ok(pushed.get("pushed") and not hook_marker.exists()
           and _git(remote_dir, "rev-parse", branch).stdout.strip() == _git(brain, "rev-parse", "HEAD").stdout.strip(),
           f"once the owner confirmed the remote the push goes through with --no-verify and the brain's pre-push hook never ran ({pushed})")
        # pull --rebase at session start: a commit on the remote and a leftover here, so the local commit is rewritten
        subprocess.run(["git", "--git-dir", str(remote_dir), "symbolic-ref", "HEAD", f"refs/heads/{branch}"], check=True)
        _git(brain, "branch", "-q", "--set-upstream-to", f"origin/{branch}")  # as a brain cloned from its remote has
        other = Path(tmp) / "other"
        subprocess.run(["git", "clone", "-q", str(remote_dir), str(other)], check=True)
        for key, value in (("user.name", "mem-forever test"), ("user.email", "test@example.invalid"),
                           ("commit.gpgsign", "false")):
            _git(other, "config", key, value)
        (other / "memory" / "note-remote.md").write_text("---\ntype: project\nname: note-remote\ndescription: from another machine\n---\n\nremote note\n", encoding="utf-8")
        _git(other, "add", "memory/note-remote.md")
        _git(other, "-c", "core.hooksPath=" + os.devnull, "commit", "-q", "-m", "from another machine")
        _git(other, "-c", "core.hooksPath=" + os.devnull, "push", "-q", "origin", "HEAD")
        (brain / "memory" / "note-three.md").write_text("---\ntype: project\nname: note-three\ndescription: a note\n---\n\nthird note\n", encoding="utf-8")
        rebased = plugin.MemForeverProvider({"repo": str(brain)})
        rebased.initialize("session-0004", hermes_home=str(home), platform="cli", agent_context="primary")
        rebased.shutdown()
        local_log = _git(brain, "log", "--format=%s", "-5").stdout
        ok("from another machine" in local_log and "mem-forever (previous session)" in local_log and not hook_marker.exists(),
           "session start commits the leftover and pulls with --rebase, and no post-rewrite, post-checkout, post-commit or reference-transaction hook runs"
           + f" ({local_log.splitlines()}, hooks fired: {hook_marker.read_text(encoding='utf-8').split() if hook_marker.exists() else []})")
        # the git the engine starts gets the same setting through the environment
        (brain / "memory" / "note-four.md").write_text("---\ntype: project\nname: note-four\ndescription: a note\n---\n\nfourth note\n", encoding="utf-8")
        _git(brain, "add", "memory/note-four.md")
        engine_like = subprocess.run(["git", "-C", str(brain), "commit", "-q", "-m", "as the engine commits"],
                                     capture_output=True, text=True, env=provider._env(), check=False)
        ok(engine_like.returncode == 0 and not hook_marker.exists(),
           "a plain git commit with the environment the engine gets runs no pre-commit, post-commit or other hook")
        # the first clone runs with the same empty hooks directory
        cloned = plugin.MemForeverProvider({"repo": str(Path(tmp) / "cloned-brain"), "remote": str(remote_dir)})
        cloned.initialize("session-0005", hermes_home=str(home), platform="cli", agent_context="primary")
        cloned.shutdown()
        ok((Path(tmp) / "cloned-brain" / "BRAIN.md").is_file() and not (Path(tmp) / "cloned-brain" / "hook-ran.txt").exists(),
           "a brain given only as a remote is cloned with the plugin's empty hooks directory")
        for name in hook_names:
            if name in saved_hooks:
                (hooks_dir / name).write_bytes(saved_hooks[name])
            else:
                (hooks_dir / name).unlink()

        # subagent and cron runs never write
        sub = plugin.MemForeverProvider({"repo": str(brain)})
        sub.initialize("session-0003", hermes_home=str(home), platform="cli", agent_context="subagent")
        before = (brain / "log" / f"{today}.md").read_text(encoding="utf-8")
        sub.sync_turn("a subagent's user message", "reply", session_id="session-0003")
        sub.shutdown()
        ok((brain / "log" / f"{today}.md").read_text(encoding="utf-8") == before, "a subagent run does not log")
        refused = json.loads(sub.handle_tool_call("mem_forever", {"action": "commit", "text": "x"}))
        ok("error" in refused and "read-only" in refused["error"], "commit is refused in a subagent run")
        ok("subagent run" in sub.system_prompt_block(), "the subagent's system prompt says the brain is read-only")
        ok("## handoff/CURRENT.md" in sub.prefetch("status?"), "a subagent still reads the hand-off")

        # config schema and backup paths
        schema = provider.get_config_schema()
        ok([f["key"] for f in schema] == ["repo", "remote"] and not any(f.get("secret") for f in schema),
           "config schema: repo and remote, no secrets")
        ok(provider.backup_paths() == [str(brain)], "backup_paths names the brain outside hermes_home")

    print(f"hermes plugin tests: {passed} passed ({'stubbed Hermes' if stubbed else 'real Hermes'})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
