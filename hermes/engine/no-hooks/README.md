# no-hooks

The Mem-Forever Hermes provider runs every git command with `core.hooksPath` set to this directory, and hands the same setting to the git its engine starts. It holds no hook, so no git hook of the brain repository (`tools/hooks`, `.git/hooks`, any kind) runs when the provider commits, pushes, pulls or clones. The template's gate is run by the provider itself through its pinned `engine/brain.py`. Keep this directory free of hooks.
