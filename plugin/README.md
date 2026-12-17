# Mem-Forever

Every AI tool forgets you. This one doesn't. Ever.

One Git repository is your agent brain: a profile of how you work, one file per memory, a hand-off note that says where the last session stopped, and a log of your own words. Any session, in any tool, reads the brain first and picks up where the last one left off. Survives every session, every tool, every migration.

## What this plugin adds

One skill, `mem-forever`, that teaches Claude the reading and writing discipline of a Mem-Forever brain:

- at the start of a session, read the hand-off note, the profile and the memory index, and say in two sentences what was done, what comes next and what is unverified;
- judge each next item before acting on it: a boundary stops it, missing evidence asks one question, the owner's call waits;
- save a memory the moment it is learned, one file each, and commit every save;
- update the hand-off at every milestone, before the context is compacted and at the end of a session;
- review a hand-off that another model wrote before merging it;
- never say "DNA" or "gene" to the user; say "I saved some notes".

The plugin ships Markdown only: no automatic triggers, no code, no server. It never reads, writes or prints a key or a sign-in value of any kind; the owner's keys stay with the owner's own tooling, outside this plugin.

## Getting a brain

Create a private repository of your own from [ilang-ai/Mem-Forever](https://github.com/ilang-ai/Mem-Forever) and follow its BRAIN.md. The plugin reads and writes an existing brain; it does not create one, and it never makes a repository public.

## License

MIT. Author: iLang Inc. Powered by iLang v5.0, [ilang.ai](https://ilang.ai).
