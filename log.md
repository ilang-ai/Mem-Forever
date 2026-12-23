# Changelog

One `## YYYY-MM-DD` section per day, newest first, prose bullets (OKF v0.2 reserved file). Record changes to the layout, rules and tools here. Memories go to `memory/`, progress goes to `handoff/CURRENT.md`.

## 2026-12-23

- Mem-Forever 3.4.1, `tools/brain.py` 2.5: the expiry rule tests the source. `provenance_scan` marked every `conf:tentative` FACT, LESSON or EXCLUDE older than TENTATIVE_TTL as `tentative_expired` without reading `by:`, `provenance repair` removed it, and the summary line still said nothing owner-sourced was touched; found on an AI-Brain copy of 2026-12-20, reproduced on main with four tentative facts 31 days old, one source each, all four gone. The tentative branch now carries the same test as the branch under it, `by not in OWNER_SOURCES`; `test_t25` keeps the four blocks: three stay, `agent_inferred` goes. The Decay bullet and the Coming-from-2.1 sentence of the skill (and so the five instruction files, the Hermes skill copy and the plugin skill) now say so; the Hermes engine copy is the same file, byte for byte.

## 2026-12-19

- `tools/brain.py` 2.4: the secret scan now skips `.webp`, `.avif`, `.ico`, `.woff`, `.woff2`, `.ttf`, `.otf`, `.eot`, `.mp3`, `.mp4`, `.webm`, `.wav` and `.ogg` like the image and archive formats it already skipped, instead of warning "not UTF-8, skipped by secret scan" once per file. Cause: a brain that carries a site's assets (DeepSeekHarness, 2026-12-19, a fresh install) showed 23 such warnings on `brain.py check` with nothing wrong. No change to the layout or the rules.

## 2026-12-10

- Mem-Forever 3.4.0, local first: the memory a client looks for is on the machine it runs on (this repository's clone there and the client's own memory store); the remote copy of the brain is read second, to cross-check; a remote-only item is a sync gap to report, never a reason to overwrite the local copy. Session Start of the skill and point 3 of `BRAIN.md` say so (the five instruction files and the Hermes copy follow), the skill's `::GENE{}` says `v:3.4`, `BRAIN.md` measures 568 tokens on o200k_base and the README names that number. Cause: on 2026-12-10 an agent that could reach only the remote copy searched it for what sat on the owner's machine, which is backed up in full every day. No change to tools/brain.py.

## 2026-11-30

- Mem-Forever 3.3.2, the Hermes plugin after the third catalog review (https://github.com/NousResearch/hermes-agent/pull/155307): `--no-verify` skips only pre-commit, commit-msg and pre-push, so post-commit, post-rewrite, post-checkout, reference-transaction and the other hooks could still run from the brain's `tools/hooks`. Every git call of the provider, the first clone included, now runs with `core.hooksPath` set to the plugin's empty `hermes/engine/no-hooks`, and `_env()` puts the same setting in `GIT_CONFIG_PARAMETERS` for the git the engine starts. The plugin test drops marker hooks of eleven kinds and shows a plain `--no-verify` commit still fires post-commit while the provider's commit, push, `pull --rebase`, first clone and an engine-environment commit fire none.

## 2026-11-29

- Documentation follows the releases, no change to the tools: the skill's `::GENE{}` says `v:3.3` (it stayed at 3.2 through 3.3.0 and 3.3.1), synced to the five instruction files and `hermes/skills/`; README (en, zh) gains the 3.2 section and the 3.2.1 and 3.3.1 notes, the zh README gains 3.3, and its 3.1 section no longer carries the 3.2 test count; the bootstrap commit message names the template instead of 3.0; CITATION.cff `date-released` is 2026-11-26, the day of 3.3.1. `.gitattributes` keeps `BRAIN.md` and the grammar cards LF on every checkout: on Windows with `core.autocrlf` the CR bytes took `BRAIN.md` from 1992 to 2007 bytes and `check` warned against the 2000-byte gate on a fresh template.

## 2026-11-26

- Mem-Forever 3.3.1, the Hermes plugin after the second catalog review (https://github.com/NousResearch/hermes-agent/pull/155307): the brain repository's own git hooks are never run by the provider. It commits and pushes with `--no-verify` and runs the template's gate itself through its pinned engine first: `review --staged` and `check` before a commit, and before a push that carries memory the pre-push guard (private paths in the diff, `brain.allowPush.<remote>`, `remote-check <url>`), with the same refusals and the same one-time confirmation. The test replaces `tools/hooks/pre-commit` and `pre-push` with scripts that leave a marker and checks that a commit, a refused commit (an exclusion without `out:`), a refused push (a remote the engine cannot classify) and a confirmed push never run them. README and the module docstring say so, and name the one lookup the push guard makes (api.github.com or gitee.com, repository name only).

## 2026-11-24

- Mem-Forever 3.3.0: `brain.py log owner <deepseek_data-….zip or directory> --from deepseek` brings the owner's questions from a DeepSeek chat export (export format 3) into `log/`, one `::EVENT{}` per question on the kept branch of each conversation, on the day of the question by this machine's clock with `utc:` kept, `[files: …]` for attachments, `src:conversation#message` so a second run adds nothing; answers, thinking and edited-away questions are not read; `--dry-run` counts. brain.py 2.3, 45 scenarios.
- Mem-Forever 3.2.1, the Hermes plugin after the catalog review (https://github.com/NousResearch/hermes-agent/pull/155307): the engine the plugin runs is its own pinned copy, `hermes/engine/brain.py` (byte-identical to `tools/brain.py`, checked by the tests and by CI), run with the brain as `--repo`; the brain's own `tools/brain.py`, which `git pull` and the upstream sync can change, is never executed by the plugin. git and the engine get a minimal environment (PATH, HOME, locale, `GIT_*`, `SSH_*`, `GPG_*`, proxies, `BRAIN_*`), not Hermes's provider keys. `ledger_verify` leaves the model tool: a row's `verify` command is the owner's to run in a terminal. 38 scenarios.

## 2026-11-13

- `hermes/`: the brain as a Hermes Agent memory provider plugin (`hermes plugins install mem-forever`, `hermes memory setup`). At session start it saves what a previous session left under `soul/ memory/ handoff/ log/`, pulls the brain and puts `BRAIN.md` in the system prompt; the first turn gets the hand-off, the soul and the index; the owner's words go to `log/` through `brain.py log owner`; before compression and at session end it commits and pushes the four directories and hands the `::PROGRESS` line to the summary; one tool `mem_forever` runs the engine (status, check, ledger_verify, unlock, handoff_review, recognize, log, commit, pull). Subagent and cron runs read only. `hermes/skills/mem-forever/SKILL.md` is the same skill body; `hermes/test_hermes_plugin.py` runs 33 scenarios in a temporary brain with or without Hermes installed. Version stays 3.2.0.

## 2026-11-08

- Mem-Forever 3.1: a value has three states (plain in a process, encoded at rest with `env/pepper`, sealed when pairing); grants live in the machine's git config (`brain.py grant`); the secret scan harvests into ledger rows instead of refusing commits (`ledger harvest`, `migrate-cc`); `evidence add` records `owner_claimed` unless a transcript backs it; `unlock` takes the hand-off scope; `check` warns when the hooks are off on a clone; `paste` masks. brain.py 2.1, 37 scenarios.
- Mem-Forever 3.0: the ledger (`env/ledger.env`) replaces the vault; `log/` keeps the owner's words; `brain.py` 2.0 adds ledger, unlock, otp, pair, unseal, log, recognize, evidence, provenance, review, import, verify, instructions, remote-check, migrate-2to3; hooks under `tools/hooks/`; every block carries `by:`.
- Repository created from the Mem-Forever template.
