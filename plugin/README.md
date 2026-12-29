# Mem-Forever

Every AI tool forgets you. This one doesn't. Ever.

One Git repository is your agent brain: a profile of how you work, one file per memory, a hand-off note that says where the last session stopped, and a log of your own words. Any session, in any tool, reads the brain first and picks up where the last one left off. Survives every session, every tool, every migration.

## What this plugin adds

One skill, `mem-forever`, that teaches Claude the reading and writing discipline of a Mem-Forever brain:

- at the start of a session, read the hand-off note, the profile and the memory index, and say in two sentences what was done, what comes next and what is unverified;
- judge each next item before acting on it: a boundary stops it, missing evidence asks one question, the owner's call waits;
- prepare a memory the moment it is learned, one file each, and ask before every save and every upload;
- update the hand-off at every milestone, before the context is compacted and at the end of a session;
- review a hand-off that another model wrote before merging it;
- set up a new brain from plain Markdown files, in the folder you choose, after you say yes;
- never say "DNA" or "gene" to the user; say "I saved some notes".

The plugin is complete in itself: everything a brain needs is written in the skill, and Claude writes every file by hand. It ships Markdown only: no automatic triggers, no code, no server, no setup step outside the plugin. It never reads, writes or prints a key or a sign-in value of any kind.

## Where the brain lives

A brain is a folder of plain Markdown files, best kept as a private repository of your own. If you have none, the skill offers to create one where you say, and writes each file itself. Nothing is written to your files, and nothing is sent to a remote copy, before you have said yes to that save or that upload. The plugin never makes a repository public.

## License

MIT. Author: iLang Inc. Powered by iLang v5.0, [ilang.ai](https://ilang.ai).
