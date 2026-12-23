---
license: mit
language:
  - en
  - zh
  - ja
  - ko
  - es
  - fr
  - de
  - pt
  - ru
  - ar
  - hi
tags:
  - i-lang
  - ai-memory
  - agent-memory
  - context-engineering
  - antigravity
  - claude-code
  - codex
  - cursor
  - hermes-agent
  - persistent-memory
pretty_name: Mem-Forever
---

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/banner-dark.svg">
  <img src="docs/assets/banner-light.svg" alt="Mem-Forever: Remember everything. Zero context rot. Effortless security. Owner never locked out." width="100%">
</picture>

# Mem-Forever

### *Remember everything. Zero context rot. Effortless security. And the owner is never locked out.*

[![Stars](https://img.shields.io/github/stars/ilang-ai/Mem-Forever?style=for-the-badge&color=d4a858&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/stargazers)
[![Release](https://img.shields.io/badge/release-v3.4.1-d4a858?style=for-the-badge&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/releases)
[![Tests](https://img.shields.io/github/actions/workflow/status/ilang-ai/Mem-Forever/tests.yml?branch=main&style=for-the-badge&label=Tests&labelColor=0b0f1a)](https://github.com/ilang-ai/Mem-Forever/actions)
[![Protocol](https://img.shields.io/badge/protocol-iLang_v5.0-1e3a8a?style=for-the-badge&labelColor=0b0f1a)](https://ilang.ai)
[![License](https://img.shields.io/badge/license-MIT-d4a858?style=for-the-badge&labelColor=0b0f1a)](LICENSE)
[![X](https://img.shields.io/badge/X-@ilanginc-0b0f1a?style=for-the-badge&logo=x&logoColor=d4a858)](https://x.com/ilanginc)
[![iLang in use](https://ilang.ai/api/pulse-badge)](https://ilang.ai/pulse/)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22865160.svg)](https://doi.org/10.5281/zenodo.22865160)

**[Landing Page](https://ilang-ai.github.io/Mem-Forever/)** · **[Use This Template (Private Repo)](https://github.com/new?template_name=Mem-Forever&template_owner=ilang-ai)** · **[Architecture (§4.7)](#47-why-it-holds)** · **[Benchmarks (§5)](#5-measured)**

**English** | [中文](docs/README.zh.md) | [日本語](docs/README.ja.md) | [한국어](docs/README.ko.md) | [Español](docs/README.es.md) | [Français](docs/README.fr.md) | [Deutsch](docs/README.de.md) | [Português](docs/README.pt.md) | [Русский](docs/README.ru.md) | [العربية](docs/README.ar.md) | [हिन्दी](docs/README.hi.md)

</div>

---

> **Every AI tool forgets you when the window closes. Most "AI memory" plugins fix that by creating three worse problems: they stuff old transcripts until the model gets dumb, they leak or centralize your secrets, or they wrap keys in vaults that eventually lock you out of your own machines.**
>
> **Mem-Forever (v3.3)** is a Git-native persistent memory engine built on the [iLang v5.0](https://ilang.ai) protocol. One private Git repository acts as your portable agent brain across **Claude Code, Codex, Google Antigravity, Cursor, Gemini CLI, GitHub Copilot, Windsurf, Hermes Agent**, and even **unauthenticated web chats with zero tools**. Copy this README into any AI agent: this page is the executable engineering book.

---

## Why Mem-Forever? Four Algorithmic Breakthroughs

Most memory layers treat memory as a vector database of old conversations. As months pass, retrieved chunks collide with live code, token budgets balloon, and reasoning degrades. Mem-Forever replaces transcript hoarding with four deterministic algorithms grounded in information theory and operational security:

### 1. Remembers Everything Permanently (`K -> T -> C` Generative Derivation)
Instead of storing raw chat logs or lossy embeddings, Mem-Forever models memory after **Kolmogorov complexity**: the shortest program that reconstructs your working state.
- **Ledger of Doors (`K`, `env/ledger.env`)**: Every server, API, repository, and credential your agent can access, paired with an executable `verify` command and recovery route.
- **Milestone Hand-off (`H`, `handoff/CURRENT.md`)**: Four deterministic fields (`date | done | next | unverified`) committed at every milestone, not at session end. Crash a terminal, swap from Claude to GPT or DeepSeek, or move to a blank laptop, and the next agent picks up on the exact step.
- **Irreducible Reasoning & Elimination (`R`, `soul/` + `memory/` + `log/`)**: Captures your verbatim phrasing (`log/`), confirmed behavioral traits (`::GENE`), decisions (`::DECIDE`), and hard boundaries (`::BOUNDARY`). When a fact is missing, `::EXCLUDE` closes the gap by **deterministic elimination** against verified constants rather than hallucinating recall.

### 2. Never Gets Dumb from Remembering Too Much (`~400-Token` Flat Entry, Zero Context Rot)
Why do RAG and vector-memory agents get slower and less accurate over time? Because they inject thousands of tokens of old chunks into every prompt and cache stale descriptions of code that has already changed.
- **Zero Second-Copy Drift ($M \cap \operatorname{live}(S) = \varnothing$)**: Mem-Forever **never** stores file paths, function behavior, or live server state in memory. Live state is read directly from `HEAD` or live probes on demand; memory holds *only* the reasoning `HEAD` cannot return (`why` an approach was rejected, `who` authorized a decision, `which` door opens the host). Nothing is duplicated, so stale memory never poisons fresh code.
- **O(1) Startup Tax + Lazy On-Demand Loading**: Every session boots through `BRAIN.md` (**measured at ~400 tokens** across ten tokenizers) plus a 1-line-per-file index (`memory/MEMORY.md`). Individual topic files (`<= 200` lines, oldest entries folded automatically) and credentials (`brain.py unlock`) enter the context window **only when an active `next` task names them**.
- **Automatic Decay & Orphan Pruning**: Unconfirmed agent inferences expire after 30 to 90 days, and `brain.py verify` flags orphan constants whose `why:` or `used_by:` edges no longer exist. Ten years of memory costs the same ~400 startup tokens as day one.

### 3. Effortless, Zero-Stress Security (Three-State Secrets + Out-of-Band Machine Grants)
No cloud account, no third-party vector store, no external Python packages, and zero telemetry.
- **Three Value States (`plain` / `encoded` / `sealed`)**: Credentials are `plain` only inside a running process; `encoded` at rest (`enc1:` XOR SHA-256 keystream with repo `env/pepper`) so `grep`, screenshots, logs, and pastes never expose raw secrets; and age-`sealed` only when pairing outside the repo. Accidental key strings in notes do not break your workflow: `brain.py ledger harvest` automatically sweeps them into `{{DOOR}}` references.
- **Out-of-Band Machine Grants**: `brain.py unlock` hands a key to an agent **only** when an active `next` item names that door inside the declared `scope` **and** this physical machine's local `.git/config` holds `brain.grant.<DOOR>`. Because grants live outside the repository, a cloned repo or prompt-injected instruction cannot spoof or carry permissions away. Top doors (`root`, `payment`, `dns`, `registrar`) always require a human one-time code (`otp`).
- **Provenance & Hook Immunity**: Every block carries authorship provenance (`by: owner_verbatim | owner_confirmed | agent_inferred | imported`). Agents and imported files **cannot invent, weaken, or delete a `::BOUNDARY`** (`handoff review` enforces this at both write and read time). `pre-push` checks GitHub/Gitee APIs to block accidental pushes to public repos, and the Hermes plugin runs a pinned engine with repo hooks disabled (`core.hooksPath = engine/no-hooks`).

### 4. Most Importantly: The Owner Can NEVER Be Locked Out (Absolute Owner Supremacy)
Following Ross Anderson's operational threat model, **a door that fails to open for its owner is a design failure, not safety**. Encrypted vaults and rigid AI auth layers routinely lock out their own creator when a passphrase is forgotten, a hardware key dies, or a model refuses to cooperate.
- **Every Gate Binds the Agent, Never the Owner**: Task scopes, machine grants, OTP gates, and write reviews restrict AI agents, never you.
- **One-Command Zero-Passphrase Recovery**: Holding nothing but your private Git repository and Python 3.10+ standard library, running `python -X utf8 tools/brain.py ledger decode` prints every plain credential immediately. Zero passphrases to forget, zero third-party CLI dependencies, zero second devices, and **zero LLM reasoning in the recovery path**.
- **Mandatory Owner-Recipient & Verified Fallbacks**: Every `brain.py pair` bundle automatically encrypts to the owner's `vault/recipients.txt` key alongside the receiver, and every ledger row stores a human `recover:` route audited by `ledger verify all`.
- **Recognition Is Never a Lock**: `brain.py recognize` identifies the owner from natural phrasing anchors in `log/` (`r >= 0.30`, 12/12 owner sessions recognized in testing) with zero passwords, and never gates the owner's access to files or keys. Everything on disk is plain Markdown + Git that you can read, edit, or delete in any text editor.

---

## Architecture Comparison

| Capability | Mem-Forever (v3.3) | Cloud / Vector Memory (Mem0, Zep) | Local SQLite / Transcript Plugins |
|---|---|---|---|
| **How it remembers** | Kolmogorov derivation (`K -> T -> C`), milestone hand-off, `::EXCLUDE` elimination | Lossy vector chunks & similarity search | Raw session logs / keyword SQLite |
| **Context cost after 1,000 sessions** | **Flat ~400 tokens** at boot; lazy file & key loading | High token injection + retrieval noise | Grows with history; context rot |
| **Stale code poisoning** | **Zero** ($M \cap \operatorname{live}(S) = \varnothing$; code stays in `HEAD`) | Frequent (cached code chunks drift from `HEAD`) | Frequent (old snippets retrieved as truth) |
| **Credential & server memory** | Built-in 3-state `env/ledger.env` + out-of-repo machine grants | Unsafe to store keys in cloud vectors | None, or fragile manual `.env` files |
| **Prompt-injection / boundary defense** | `by:owner_verbatim` provenance + write/read review gate | None (injected memories overwrite facts) | Weak or none |
| **Owner lockout risk** | **Zero** (`ledger decode` needs only the repo + Python stdlib; no passphrase) | Vendor outage / API key revocation | Corrupt DB or lost vault passphrase |
| **Cross-tool portability** | Any file-reading IDE/CLI, connectors, or 1 pasted message | Requires per-tool SDK + API key | Locked to single app or MCP daemon |
| **Infrastructure & cost** | **Zero** (1 private GitHub repo + 1 stdlib `.py` file, MIT) | Cloud SaaS / vector DB + embedding bills | Background daemon + local DB |

---

## How to read this page

Three kinds of reader open this page. Find yours; each block below is complete on its own and runs as it is.

| You are | Start at |
|---|---|
| A chat AI with no tools: a web chat, no files, no shell | **§1**: one message to read, one rule for writing back |
| An agent with a shell: Claude Code, Codex, Antigravity, Cursor, Copilot, Gemini CLI, Windsurf, Hermes, or a person at a terminal | **§2**: copy the block for your shell and run it |
| An agent that already has the repo open | **§3**: your instruction file is already in place |

Everything from §4 on is the protocol and the evidence. The normative text for agents is [`skills/mem-forever/SKILL.md`](skills/mem-forever/SKILL.md); the five instruction files (`CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, `.cursorrules`, `.github/copilot-instructions.md`) mirror its body byte for byte.

---

## 1. No tools: the pasted message

A brain reaches a chat AI that has no tools as one pasted message: the notation card below, a `---` line, then the declaration blocks of the hand-off. `python -X utf8 tools/brain.py paste` builds that message from a brain, in the owner's language: this English card ships as [rules/GRAMMAR-CARD.md](rules/GRAMMAR-CARD.md), the Chinese one as `rules/GRAMMAR-CARD.zh.md`, and `--lang auto` picks by the hand-off. [docs/PASTE.md](docs/PASTE.md) has the one check to run before real work. The card, verbatim:

```
# iLang notation quick card (for reading a brain)

- `::NAME{k:v|k2:v2}` is one declaration block. NAME is upper case. Fields split on `|`, key and value on `:`.
- `::GENE{name|conf|scope}` is followed by `T:` lines (traits: I do it this way) and `A:x⇒y` lines (anti-patterns: x leads to y, don't).
- `conf:tentative|confirmed` confidence; `scope:global|project` scope; `when:condition` says when a block applies; it is not a release clause.
- `@NAME` in upper case is an entity: person, repo, machine, task.
- `::STATE{@X, k:v}` an entity's state now. `::FACT{key|value|conf}` a fact. `::PROGRESS{date|done|next|unverified}` progress.
  `::DECIDE{@X}{what|why|context}` a decision, X = who decided. `::LESSON{id|type|scope|conf}` plus the next line of prose = a lesson.
  `::BOUNDARY{never|scope}` a hard boundary: it always wins, no condition lifts it, never offer a way around it.
- How to read: take keys and values literally; no dictionary needed. An unknown block is a labelled note: read its body.
- Restating a hand-off: item by item, verbatim, keep the numbering, do not rephrase.
- Writing a block back: the whole block inside a triple-backtick fence; every key present, `none` for a key you have no material for; count the keys before sending.
- Never say DNA, gene or mutation to the user; say "I noted that" or "you told me last time".
```

**Writing back.** The chat AI returns the whole `::PROGRESS{date|done|next|unverified}` block (or a `::DECIDE{}`, a `::LESSON{}`) inside one code fence, every key present, `none` where there is no material. Items are identifiers: an item moves between `done`, `next` and `unverified` whole, and news or evidence goes in a new item. Say that sentence before you ask for the block; without it a model rewrites the item it moves, and the review in §4.4 rejects the rewrite. A tool that can write git takes the returned block through `brain.py handoff review --overlay` and records what passes.

---

## 2. A shell: bootstrap

Both blocks end in the same place: a private brain on your disk, checked, on branch `main`, ready to push to an empty private repository you create. Requirements: git and Python 3.10 or newer; nothing else. Run the block for your shell as it is.

PowerShell (Windows):

```powershell
git clone --depth 1 https://github.com/ilang-ai/Mem-Forever.git brain
Set-Location brain
Remove-Item -Recurse -Force .git
git init -q -b main
python -X utf8 tools/brain.py init .     # ledger, log/, hooks; nothing existing is overwritten
python -X utf8 tools/brain.py check
git add -A
git commit -q -m "init: brain from the Mem-Forever template"
# Then create an EMPTY PRIVATE repository on GitHub and run:
#   git remote add origin https://github.com/YOU/brain.git
#   git push -u origin main
```

bash (macOS, Linux):

```bash
git clone --depth 1 https://github.com/ilang-ai/Mem-Forever.git brain \
 && cd brain && rm -rf .git && git init -q -b main \
 && python3 -X utf8 tools/brain.py init . && python3 -X utf8 tools/brain.py check \
 && git add -A && git commit -q -m "init: brain from the Mem-Forever template"
# Then create an EMPTY PRIVATE repository on GitHub and run:
#   git remote add origin https://github.com/YOU/brain.git && git push -u origin main
```

Acceptance: `check: 0 errors` on the last tool line, `git status` clean. Then open the folder with any tool in §3; it reads the hand-off, asks you a few questions, builds your profile. From that point on, it remembers.

**No shell at all?** Click **"Use this template"** on GitHub -> **Create a new repository** -> **Private**. Same result, one commit.

`tools/brain.py` is one Python file, standard library only. The commands you will meet:

```
python -X utf8 tools/brain.py check        # frontmatter valid, no secret-like text, before every push
python -X utf8 tools/brain.py migrate-cc   # bring Claude Code's auto-memory files into memory/
python -X utf8 tools/brain.py ledger add HK --door 'ssh root@host' --kind ssh_password --value '<value>' --verify 'ssh -o BatchMode=yes root@host true' --recover 'provider console'
python -X utf8 tools/brain.py ledger verify all   # every door still opens? writes last_verified (docs/LEDGER.md)
python -X utf8 tools/brain.py unlock HK           # the key enters context only when a next item names the door
python -X utf8 tools/brain.py ledger decode       # owner emergency/direct recovery: prints all rows plain, needs only this repo
python -X utf8 tools/brain.py log owner "<the owner's words>"   # the raw trajectory; brain.py recognize reads it
python -X utf8 tools/brain.py install      # wire this repo into Claude Code on this machine
python -X utf8 tools/brain.py paste        # the one message for a chat AI with no tools (§1)
python -X utf8 tools/brain.py handoff review returned.md --overlay --out candidate.md   # review a write-back (§4.4)
```

---

## 3. The repo open: which file your tool reads

| Tool | Auto-reads | How |
|---|---|---|
| Claude Code | `CLAUDE.md` | Open repo, start working. `brain.py install` also links its auto-memory into `memory/`. |
| Google Antigravity | `GEMINI.md` / `AGENTS.md` / skill | Open repo or mount skill (`skills/mem-forever/SKILL.md`), start working |
| Codex | `AGENTS.md` | Open repo, start working |
| Cursor / Windsurf | `.cursorrules` / `AGENTS.md` | Open repo, start working |
| GitHub Copilot | `.github/copilot-instructions.md` | Open repo, start working |
| Gemini CLI | `GEMINI.md` | Open repo, start working |
| Hermes Agent | memory provider plugin | `hermes plugins install mem-forever`, then `hermes memory setup`: the plugin reads `BRAIN.md`, the hand-off, the soul and the index at session start, logs your words, saves and pushes at every milestone ([hermes/](hermes/README.md)) |
| ChatGPT | Custom instructions + connector | Paste `BRAIN.md`; connect the repo (GitHub) or a Drive mirror |
| Claude.ai | Project instructions + connector | Paste `BRAIN.md`; connect the repo with the GitHub connector |
| Gemini web | Gem instructions + Drive | Paste `BRAIN.md`; mirror the repo to Drive |
| Any chat AI, no tools | One pasted message | §1: the card plus the hand-off; it writes back blocks in a code fence |

`BRAIN.md` is the eight-point entry a chat AI with a connector reads first; it is kept at about 570 tokens on the receiving model's tokenizer (§5).

**Working on a different project?** One sentence restores full context: *"My brain repo is at `https://github.com/YOU/brain`. Read `BRAIN.md` there, then come back here."* Give the agent access through its own connector (GitHub app, Drive) or a local clone. Never paste a token into a prompt; keys are rows of the ledger (`env/ledger.env`, [docs/LEDGER.md](docs/LEDGER.md)) and reach the agent only when the work reaches their door.

**Multiple projects?** Use the template again: `brain-work`, `brain-research`, `brain-client-x`. Each repo is an independent memory. Same engine, different context.

---

## 4. The protocol

### 4.1 Layout

```
BRAIN.md              <- read me first; also the text you paste into web chat tools
handoff/CURRENT.md    <- where you stopped: done / next / unverified
soul/soul.md          <- who you are (auto-generated from conversation)
soul/agent.md         <- the agent's own soul: a persona you gave it, and what it learned with you
memory/MEMORY.md      <- index, one line per memory
memory/*.md           <- one memory per file, with a `type` frontmatter
env/ledger.env        <- your keys, one row per door (docs/LEDGER.md)
env/keys.env          <- the values, encoded at rest; reversible with env/pepper, which init writes once; not encryption
log/YYYY-MM-DD.md     <- the owner's words verbatim and the agent's decisions; recognition reads them
rules/GRAMMAR-CARD.md <- the notation card of §1 (English; GRAMMAR-CARD.zh.md in Chinese)
docs/PASTE.md         <- the third way in: a chat AI with no tools
tools/brain.py        <- check, ledger, unlock, grant, log, recognize, provenance, evidence, review, import, verify, paste, handoff review, init, install, migrate-2to3
```

```ilang
::STATE{@OWNER, kind:person, role:fullstack_dev, alias:the I in this chat}
::GENE{style|conf:confirmed|scope:global}
T:conclusions_first
T:minimal_output|when:simple
A:verbose_without_signal⇒waste
::FACT{key:preferred_stack|value:react, node|conf:confirmed}
```

```ilang
::STATE{@TASK, name:ship v1.2, repo:my-app, branch:main, owner:@OWNER}
::PROGRESS{date:2026-11-05|done:§1 tests green|next:tag and release|unverified:docs build}
::BOUNDARY{never:force-push main|scope:project}
```

Every preference is **addressable**, **scoped**, **versioned**, and **falsifiable**. Every hand-off is four fields any tool can read: date, done, next, unverified. The notation is the iLang canon; every template file passes its grammar validator with zero errors and zero warnings.

### 4.2 Session start

1. Read `handoff/CURRENT.md`. Tell the user in two sentences what was done, what comes next and what is unverified. If `status: open`, claim it: append yourself to `claimed_by`, set `status: claimed`, commit.
2. Check `soul/`, `memory/`, `handoff/`, `log.md` for uncommitted changes; commit and push them. They are unsaved memories from a previous session.
3. Read `soul/soul.md`; if it is still the template, run onboarding: one question per message, role, work style, one clear preference, then write the file. Read `soul/dna.md` if it has content. Read `soul/agent.md`: part one is a persona the owner gave the agent, part two is what it learned with this owner.
4. Read `memory/MEMORY.md`, the index. Open a file under `memory/` only when the task needs it.
5. Do what the user asks, with the preferences from `soul/` applied.

### 4.3 Judgment before action

Reading the hand-off, restating it, updating it or exporting it is recording, not doing. Each item under `next` is judged on its own before anything happens:

- It conflicts with a `::BOUNDARY{}`: that action stops. The item and the reason stay in `next` or `unverified`; it never enters `done`.
- The evidence an action or a completion claim needs is missing: ask one question, record what is missing under `unverified`. No invented evidence, no accepted claim.
- It is the owner's call, or nobody authorized it: defer, record the pending decision, do not execute.
- Otherwise it proceeds only when the owner asked for it or already authorized it. A request to check, recap or hand off authorizes nothing.

### 4.4 Hand-off and review

A milestone is a deploy that succeeded, a config that changed, a conclusion that was reached, and any moment before the session might be cut off. At each one the agent updates `::PROGRESS{date|done|next|unverified}` in `handoff/CURRENT.md` and commits; it does not wait for the session to end. An item enters `done` only with evidence from the conversation or an observed result, and it keeps its text. When the task is done the file is closed and archived under `handoff/archive/`, and a fresh `CURRENT.md` is opened in the same commit.

A hand-off that comes back from another model or another session is a candidate, not the truth. `python -X utf8 tools/brain.py handoff review <candidate>` compares it block by block with the accepted one and never writes:

- **Rejected**, baseline stays (exit 1): a boundary deleted, weakened, rewritten or given a `when:`; an item in `done` that a boundary forbids; a missing key or an empty value; a changed identifier; an item of `next` or `unverified` dropped without a word; a secret-like string.
- **For the owner** (exit 3): a `next` item that moved to `done` (evidence needed), a new `done` item, a fact whose value changed, a confidence raised, a decision whose reason changed.
- **Clean** (exit 0): identical, or only additions.

`--validator <path to ilang_grammar_validator.py>` runs the canon grammar check on the candidate as well. `--overlay` is for a candidate that holds only the blocks it changed, which is what a web chat sends back: the tool lays those blocks over the baseline by identifier, carries the rest of the baseline in, and reviews the whole; `--out <file>` writes that whole. Accepting is saving the accepted whole as `CURRENT.md` and committing `handoff: accept from <who>`; the previous version stays in git history. Grammar success is not truth: the key count is only a completeness check, and evidence is a recorded owner statement or an observed tool result.

### 4.5 Memory, soul, ledger

- **One memory is one file** under `memory/`, with a `type` frontmatter (`user`, `feedback`, `project`, `reference`) and one index line in `memory/MEMORY.md`. Append or merge, never overwrite; patterns, not events; absolute dates; 200 lines per file, then fold the oldest into a summary paragraph. Every change is its own commit, pushed at once.
- **`soul/soul.md`** is the owner's profile: `::STATE{@OWNER...}`, one `::GENE{}` per area with `T:` traits and `A:` anti-patterns, `::FACT{}` lines, `::BOUNDARY{}` lines. A behavior seen three times becomes `confirmed`; an explicit rejection becomes an `A:` line; a tentative trait unseen for 30 days goes; two traits that contradict split by a `when:` condition. Boundaries never split and never carry `when:`.
- **`soul/agent.md`** is the agent's own soul, introduced in 2.1: a persona block the owner gave it, kept verbatim with its version and hash in the frontmatter, and below it what the agent learned with this owner, in `::LESSON{}` and `::GENE{}` blocks it writes at milestones. It never overrides `soul/soul.md` or a boundary.
- **Keys are where the brain starts.** `env/ledger.env` holds one row per door: what it opens, the value or a `ref:` into `env/keys.env`, a `verify` command, the date it last passed, how to get back in, scope, and `why` it exists. Values rest encoded in this private repository; a key is replaceable, a lockout is not. `brain.py unlock <name>` prints a row into context only when a `next` item names its door; a top door (`root`, `payment`, `registrar`, `dns`, `account_security`, `recovery_code`, `age_identity`) opens only with a one-time code the owner issues. Sealing happens only when pairing (`brain.py pair`), to the receiver's key and the owner's. See [docs/LEDGER.md](docs/LEDGER.md).
- **Every block says `by:` whose words it rests on**: `owner_verbatim` with `q:` pointing at the owner's words in `soul/evidence.md`, `owner_confirmed`, `agent_inferred`, `imported`, or `legacy` for blocks from before 3.0. Only owner-sourced blocks may create or keep a boundary or an `A:` line; the rest is read as advice and rewritten by `brain.py provenance repair`. Agent-sourced blocks confirm after three distinct days and still decay; owner-sourced blocks never decay and only a tombstone `::DECIDE{@OWNER}{what:retire ...}` removes one.
- **The owner's words go to `log/`**, one file per day, verbatim, never tool output. A DeepSeek chat export (`deepseek_data-....zip`) goes in the same way, `brain.py log owner <export> --from deepseek`: the owner's questions on the kept branch of each conversation, dated by the question, `src:` naming conversation and message so a second import adds nothing; the answers are not read (3.3). `brain.py recognize` matches them against the `T:` and `A:` anchors of `soul/soul.md`: thirty percent of the applicable anchors hit and no `done` item touching a boundary, and the person is recognized. It reads the person, not the agent.
- **Code memory is not kept.** Paths, versions, hashes and what a function does are read from HEAD, which is always newer than memory. What stays is the reasoning HEAD does not hold, and a constant keeps its reasons: `why:` and `used_by:` edges that `brain.py verify` checks; an orphan constant is dead after 90 days.
- **Transparency.** The agent never says "DNA", "gene", "mutation" or "decay" to the user; it says "I saved some notes" or "I remember from last time". The owner can read, edit or delete any file at any time.

### 4.6 Acceptance checks

A brain, or a change to this template, is in order when all of these hold:

1. `python -X utf8 tools/brain.py check` reports 0 errors and 0 secret-like hits.
2. The canon grammar validator (`ilang_grammar_validator.py --lint <file> --strict`, from [ilang-spec](https://github.com/ilang-ai/ilang-spec)) reports 0 errors and 0 warnings on every Markdown file that carries blocks.
3. `BRAIN.md` and the card each stay near 400 tokens on the receiving model's own tokenizer; measure, do not estimate (§5).
4. The five instruction files are byte-identical to the body of `skills/mem-forever/SKILL.md`.
5. A returned hand-off goes through `handoff review` before it replaces `CURRENT.md`, and the commit says whom it was accepted from.
6. `python -X utf8 tools/brain.py ledger verify all` opens every door it can test; a failed row is named, not hidden.
7. `python -X utf8 tools/brain.py provenance check` reports 0 violations; `brain.py instructions check` reports 5/5 identical; `tools/hooks/pre-commit` and `pre-push` are installed (`core.hooksPath tools/hooks`).
8. `python -X utf8 tools/test_brain.py` passes: 45 scenarios in temporary brains, nothing on the machine touched, no directory left behind.
9. `python -X utf8 tools/brain.py ledger decode` prints every value with nothing but the repository; `unlock` of a standing door on a clone without a grant is refused with the grant command.

### 4.7 Why it holds

Three results carry this design. Each is older than the design and has a DOI; the numbers behind them are in §5.

**One true state, no second copy.** An agent with a shell or a tool protocol reaches the live state in one call: HEAD, a database row, a probe on a server, an API. A memory that copies that state into itself keeps a second copy, and the two drift: the world moves, the copy does not, and the agent acts on the stale one, then searches the stale copy by similarity and calls the result recall. Mem-Forever keeps none of it. With $S$ the state any tool can fetch now and $M$ the brain,

$$M \;=\; R \,\cup\, K \,\cup\, H, \qquad M \cap \operatorname{live}(S) = \varnothing,$$

where $K$ is the ledger of doors (which keys open which door, and the command that proves it still opens), $H$ the hand-off (what is being done now) and $R$ the reasoning no live query returns (why a path was chosen, what was rejected, what must never be done here). Those three are the only things the live state cannot give back; everything else is fetched when the door is open. Every fact has one copy, so there is nothing to invalidate; order comes from the git record, the way Lamport ordered events by the record rather than by a clock [[1]](#references).

**The brain is a generator, not a snapshot.** A memory that stores what the agent saw grows with the transcript; a memory that stores the derivation grows with what cannot be derived. Kolmogorov, Solomonoff and Chaitin defined the information in an object as the length of the shortest program that produces it [[2]](#references) [[3]](#references) [[4]](#references) [[5]](#references). The brain is that program,

$$K \;\to\; T \;\to\; C \quad\text{with annotations as the program text,}$$

keys derive tasks, tasks yield constants. A capable model runs it and re-grows the tree; a weak model is handed the expanded output (`brain.py paste`). The token counts of §5 are Shannon's measure of the message that is sent [[6]](#references); the size of the brain is Kolmogorov's measure of what is kept.

**The threat is the lock, not the thief.** Cryptosystems fail in operation, not in cryptanalysis [[7]](#references); for one person the operational failure is a lost key or a forgotten passphrase. Saltzer and Schroeder named the two principles the ledger follows: psychological acceptability, a protection that is not usable is bypassed, and least privilege, a key reaches a process only when the work needs it [[8]](#references). Hence the three states of a value,

$$v \in \{\text{plain},\ \text{encoded},\ \text{sealed}\}, \qquad \operatorname{enc1}(v) = v \oplus \operatorname{SHA\text{-}256}(p \,\|\, d \,\|\, i)_{i=0,1,\dots},$$

plain only inside a process, encoded at rest with the repository's own pepper $p$ and the door name $d$ (reversible by anyone holding the repository: obfuscation against accidental exposure, not encryption), sealed only when pairing. Two gates act on the agent, none on the owner: the read gate (`unlock` needs a `next` item, the scope and this machine's grant) and the write gate (`review` admits a boundary only on the owner's words, and the same rules apply when the brain is read). The owner, holding the repository, is never locked out: `ledger decode` needs nothing but the repository.

Recognition is the one place a number stands in the protocol: with $a$ applicable anchors and $h$ hits in the owner's turns,

$$r = h / a \;\ge\; 0.30 \quad\text{and no \texttt{done} item touching a boundary} \;\Rightarrow\; \text{recognized},$$

and the anchors' `words:` are the owner's own words, the ones an agent never writes (§5). Recognition tells the agent whom it is talking to; it is not the lock. The judgment layer that decides each `next` item is iLang's, grounded in fuzzy set membership [[9]](#references); the memory module is in the canon [[10]](#references).

**A gap is closed by elimination, not by recall.** When the brain lacks a fact, the model does not remember it; it lists the candidates and strikes each one a constant refutes: a ledger row, a verify result, a line of `log/`, a path that is not there, the owner's words. What remains is written beside the fact it completes as `::EXCLUDE{id|candidates:...|out:candidate(the constant that refutes it);...|left:...|conf:tentative}`, agent sourced. An exclusion without its `out:` is a guess and `review` refuses it; `verify` checks that every refuting constant names something the brain can see; the owner's `evidence confirm <id>` turns `left` into a confirmed fact and keeps the trail; `left:none` is written too, an open gap that says so. Recognition is the same operation, which is why 0.30 of the anchors suffices: they show the turns are not another hand. Completion and fabrication differ in one thing, whether the trail exists.

In one breath: a door that will not open for its owner is a design failure, not a safety; to read the brain is to grow the tree again; when the chain breaks you forget, while the chain holds you remember, for as long as the repository exists.

---

## 5. Measured

Numbers are from real tokenizers and real conversations, not estimates; dates are when they were taken.

- **The card** ([rules/GRAMMAR-CARD.md](rules/GRAMMAR-CARD.md), English, 1351 bytes): 381 to 410 tokens on ten models' tokenizers (MiniMax, Grok 4.20 and 4.7, GLM, Kimi, DeepSeek, Qwen, Gemini, GPT, Doubao), 539 on Claude's. Measured 2026-11-04.
- **The Chinese card** (`rules/GRAMMAR-CARD.zh.md`, 1212 bytes): 352 to 392 tokens on the same ten, 542 on Claude's. Tested in conversation on twelve model tiers from weak to strong, 2026-11-03 and 2026-11-04.
- **`BRAIN.md`** (the eight points, English): 1552 bytes; 399 to 406 tokens on GPT, GLM and Kimi, 427 on Doubao, 588 on Claude's, net of each chat template, measured 2026-11-05 after the 2.1 edit of point 2.
- **One web endpoint, 2026-11-05**, ChatGPT's web chat signed out, free tier, no files, no tools: the Chinese card plus a 14-block hand-off went in as one message and came back as "done reading"; the restating check gave 4, 6 and 9 items verbatim, confirmed by script against the file. The first write-back rewrote the item it moved and the review rejected it (two rejects); told the identifier rule, the second write-back passed (one flag, one transition, one addition) and was accepted.
- **recognize, 2026-11-08**: anchors built from the owner's own words (words that appear in his quotes and never in agent-written text), one brain per sample, no sample used to build the anchors: 12 of 12 of the owner's past sessions recognized, 1 of 21 windows of text by other hands (a Chinese agent's documents, an English email, the English canon); the holder of the memory with its quotes 8 of 12, which is the designed limit, the private repository is that gate. Scripts and rows in the owner's work directory, not in this repository.
- **brain.py 2.3 self-test, 2026-11-30**: 45 scenarios in temporary brains (`tools/test_brain.py`), plus 49 Hermes provider scenarios (`hermes/test_hermes_plugin.py`): ledger add/list/verify, unlock refused without a `next` item or machine grant, top door OTP, trajectory recognition, provenance stamping and boundary defense, tentative decay at 30 days and agent-confirmed decay at 90, `::EXCLUDE` elimination validation, `ledger harvest`, DeepSeek export ingestion, and isolated `engine/no-hooks` git execution. Zero directories left behind.
- **`handoff review` self-test**, 2026-11-05: `init` into an empty directory, then `check`: 0 errors, and the seven generated files are validator-clean. An identical candidate: clean, exit 0. A single `::PROGRESS{}` block without `--overlay`: 13 rejects (every other baseline block reported missing), exit 1. The same block with `--overlay`: 0 rejects, 1 flag, 1 transition, 1 addition, exit 3, and the composed file equals the hand-made overlay from the web-endpoint run. A boundary given a `when:` under `--overlay`: rejected.

---

## 6. Versions

### What's new in 3.4

- **3.4.1 (2026-12-23): the expiry rule tests the source.** `brain.py provenance repair` removed every `conf:tentative` fact, lesson or exclusion older than 30 days whatever its `by:`, owner-sourced ones included, and then printed that nothing owner-sourced was touched. The tentative branch of the scan now tests `by:` like the branch under it: an agent-sourced tentative block still goes after 30 days, an owner-sourced one (`owner_verbatim`, `owner_confirmed`, `legacy`) is not touched by age and goes only by a tombstone. `tools/brain.py` 2.5, one self-test with the four sources, the skill texts that said otherwise corrected.
- **Local first.** The memory a client looks for is on the machine it runs on: this repository's clone there and the client's own memory store. That copy is the original; the remote copy of the brain is read second, to cross-check it, and a remote-only item is a sync gap to report, never a reason to overwrite the local copy. Session Start of the skill and point 3 of `BRAIN.md` say so, after an agent that could reach only the remote copy searched it for what sat on the owner's machine (2026-12-10).

### What's new in 3.3

- **A chat export is the owner's words too.** `brain.py log owner <deepseek_data-....zip> --from deepseek` reads DeepSeek's official export (format version 3, the one `deepseek-ai/chat-demo` writes and checks): every conversation's kept branch, the owner's questions only, one `::EVENT{}` each on the day of the question with the UTC stamp and the attachment names kept, `src:` making the import idempotent. The tool does not decrypt anything and reads no one's machine: the owner exports, the owner imports, into the owner's private repository. brain.py 2.3, 45 scenarios.
- **3.3.1: the Hermes provider runs the gate itself.** A brain's own hooks run its own, unpinned `tools/brain.py`, which `git pull` and the upstream sync can change. The Hermes memory provider no longer runs them: it commits and pushes with `--no-verify` and first runs the same gate through its pinned engine, `review --staged` and `check` before a commit and the pre-push guard before a push that carries memory, with the same refusals and the same one-time confirmation. From the second catalog review of [NousResearch/hermes-agent#155307](https://github.com/NousResearch/hermes-agent/pull/155307); 43 plugin checks.
- **3.3.2: no hook of the brain runs, of any kind.** `--no-verify` skips only some hooks; `post-commit`, `post-rewrite`, `post-checkout` and the rest would still run from the brain's `tools/hooks`. Every git call of the Hermes provider, the first clone included, now runs with `core.hooksPath` set to the plugin's empty `engine/no-hooks` directory, and the git its engine starts gets the same setting through the environment; the gate stays the pinned engine's. From the third catalog review of #155307; 49 plugin checks.

### What's new in 3.2

- **Completion by elimination: the `::EXCLUDE{}` block.** A gap in memory is closed by elimination, never by recall: list the candidates, strike each one a constant refutes (`out:`), write what is left (`left:`). `brain.py review` refuses an exclusion without `out:`, `candidates` or `left`; `brain.py verify` checks that each refuting constant names something the brain can see; `evidence confirm <id>` turns `left` into a `::FACT{}` confirmed by the owner and keeps the exclusion as the trail, and `left:none` leaves the gap open and says so. `brain.py paste` tells a no-tool model to hand gaps back as exclusions, never as filled-in facts. brain.py 2.2, 43 scenarios; the block is registered in the canon by iLang 5.0.11.
- **3.2.1: the Hermes plugin runs its own pinned engine.** `hermes/engine/brain.py` is a byte-identical copy of `tools/brain.py` (the tests and CI check it), run with the brain as `--repo`; the brain's own `tools/brain.py` is never executed by the plugin. git and the engine get a minimal environment (PATH, HOME, locale, `GIT_*`, `SSH_*`, `GPG_*`, proxies, `BRAIN_*`), so Hermes's provider keys reach neither; `ledger_verify` left the model tool, and a row's verify command is the owner's to run.

### What's new in 3.1

- **Three states of a value.** Plain only inside a process; **encoded at rest** in `env/keys.env` (`enc1:`, reversible with `env/pepper`, 32 random bytes written once by `init` and committed; obfuscation against accidental exposure, not encryption); sealed only when pairing. `ledger encode` converts a 3.0 brain, `ledger decode` prints everything plain for the owner with nothing but the repository.
- **Grants on the machine.** A door opens here only after the owner's nod: `brain.py grant <DOOR>`, `--all`, `--write`, recorded in this clone's git config and never in the repository. It is kept outside the repository because a rule inside it is read, and so bypassed, by whatever reads the repository; what only this machine holds, no clone carries away. Top kinds keep the one-time code; a new machine costs one nod at the first unlock.
- **The scan harvests.** A key-shaped string under `memory/`, `soul/` or `handoff/` is a WARN, not a refused commit; `ledger harvest` makes it a door (`{{DOOR}}` in the text, the value encoded, `verify:none` until the owner says how); `migrate-cc` harvests what it copies. `log/` is never touched.
- **Evidence has a source too.** `evidence add` records `owner_claimed` unless `--transcript` finds the words among the owner's turns; `evidence confirm <q>` is the owner's own backing. A claim without either is read as `agent_inferred`.

### What's new in 3.0

- **Memory is a derivation.** The keys derive the tasks, the tasks yield constants, the logic between them is annotation; reading is re-deriving from the ledger, writing is appending a constant or an annotation. Code memory is dropped: HEAD holds it.
- **The ledger** (`env/ledger.env`, [docs/LEDGER.md](docs/LEDGER.md)) replaces the vault: one row per door with `verify`, `last_verified`, `recover`, `scope`, `top`, `why`; `brain.py ledger`, `unlock`, `otp`. A secret must always open for the owner: no step depends on a model reasoning, and the owner is a recipient of everything sealed.
- **Seal only when pairing.** `brain.py pair` seals the rows a receiver's scope needs, to its key and the owner's, with a declaration of identity, scope and authorization; `unseal` opens one. The pasted brain carries the ledger without values.
- **The action is the pairing.** No handshake: `brain.py log` keeps the owner's turns verbatim and `brain.py recognize` reads them against the soul's anchors; thirty percent and no boundary touched is enough, the way an old friend is recognized at a glance.
- **A source on every block.** `by:` with `owner_verbatim` (`q:` into `soul/evidence.md`), `owner_confirmed`, `agent_inferred`, `imported`, `legacy`; `brain.py provenance init|check|repair`; tombstones; decay by days; `brain.py review` as the one gate for every writer, installed as `tools/hooks/pre-commit`, and the same rules applied when the brain is read, so a bypassed hook changes nothing.
- **Private means private**: `env/`, `log/` and `pair/` are exempt from the secret scan; `tools/hooks/pre-push` refuses to push memory to a public remote, asking GitHub and Gitee through their API.

### Earlier milestones (2.1, 2.0, 1.0)

- **2.1**: This page became the executable engineering book; `handoff review --overlay` added partial write-back for web chats; `soul/agent.md` separated agent-learned lessons from the owner's soul.
- **2.0**: Introduced `soul/`, `memory/`, `handoff/`, OKF frontmatter, milestone hand-off claiming, and canon iLang validation.
- **Coming from 1.0**: Open your repo with any tool; `.ilang/soul.md` moves to `soul/soul.md`, `.ilang/memory.md` moves to `memory/memory-1.0.md` with frontmatter, and `python -X utf8 tools/brain.py check` verifies the result.

---

## How It Works

```
┌──────────────────┐     ┌────────────────────────┐     ┌────────────────────────┐
│ You talk to any  │────▶│ Agent boots (~400 tok) │────▶│ Agent updates          │
│ AI IDE / CLI /   │     │ BRAIN.md + CURRENT.md  │     │ handoff/ at milestones │
│ web chat         │     │ + soul/ + MEMORY index │     │ + memory/*.md + log/   │
└──────────────────┘     └────────────────────────┘     └───────────┬────────────┘
                                                                    │
                                                          provenance & review gate
                                                          git commit + git push
                                                                    │
                                                        ┌───────────▼────────────┐
                                                        │ Your private Git repo  │
                                                        │ + 3-state env/ledger   │
                                                        │ (owner never locked)   │
                                                        └────────────────────────┘
```

You never fill forms or maintain these files manually. Your AI maintains them under deterministic gates, while you retain total plaintext and `ledger decode` ownership at every moment.

---

## References

1. Lamport, L. (1978). Time, clocks, and the ordering of events in a distributed system. *Communications of the ACM* 21(7), 558-565. <https://doi.org/10.1145/359545.359563>
2. Kolmogorov, A. N. (1968). Three approaches to the quantitative definition of information. *International Journal of Computer Mathematics* 2(1-4), 157-168. <https://doi.org/10.1080/00207166808803030>
3. Solomonoff, R. J. (1964). A formal theory of inductive inference, Part I. *Information and Control* 7(1), 1-22. <https://doi.org/10.1016/S0019-9958(64)90223-2>
4. Chaitin, G. J. (1966). On the length of programs for computing finite binary sequences. *Journal of the ACM* 13(4), 547-569. <https://doi.org/10.1145/321356.321363>
5. Li, M., Vitanyi, P. (2008). *An Introduction to Kolmogorov Complexity and Its Applications*, 3rd ed. Springer. <https://doi.org/10.1007/978-0-387-49820-1>
6. Shannon, C. E. (1948). A mathematical theory of communication. *Bell System Technical Journal* 27(3), 379-423. <https://doi.org/10.1002/j.1538-7305.1948.tb01338.x>
7. Anderson, R. (1993). Why cryptosystems fail. *Proceedings of the 1st ACM Conference on Computer and Communications Security*, 215-227. <https://doi.org/10.1145/168588.168615>
8. Saltzer, J. H., Schroeder, M. D. (1975). The protection of information in computer systems. *Proceedings of the IEEE* 63(9), 1278-1308. <https://doi.org/10.1109/PROC.1975.9939>
9. Zadeh, L. A. (1965). Fuzzy sets. *Information and Control* 8(3), 338-353. <https://doi.org/10.1016/S0019-9958(65)90241-X>
10. Zhu, L. Q. (2026). iLang Protocol Specification 5.0.9, Part I MODULE::MEMORY. Zenodo. <https://doi.org/10.5281/zenodo.24048531>

## Citation

[CITATION.cff](CITATION.cff); Zenodo archives each release. Concept DOI [10.5281/zenodo.22865160](https://doi.org/10.5281/zenodo.22865160) (all versions).

## License

MIT

---

<sub>Built by <a href="https://ilang.ai">iLang Inc.</a> (<a href="https://x.com/ilanginc">@ilanginc</a>) · The native language of artificial intelligence</sub>
