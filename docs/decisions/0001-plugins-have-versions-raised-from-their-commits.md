---
status: accepted
date: 2026-11-28
---

# Plugins have versions, raised from their commits

## Context and Problem Statement

Claude Code updates an installed plugin when its version changes, or, for a plugin without one, with every commit on `main`.
A version that is raised by hand is forgotten, and the change then reaches nobody.

## Considered Options

- A version, raised from the Conventional Commits as a step of its own
- No version, so every commit on `main` is one
- A release pull request that a workflow keeps open

## Decision Outcome

Chosen option: "A version, raised from the Conventional Commits as a step of its own", because it needs nobody to remember a number, and a tag signed by the owner says which commit a version is.
The marketplace's entry names the release's tag, so that a fresh installation gets the same as an updated one, and the same step moves it.
[Release a plugin](../runbooks/release-a-plugin.md) has the steps.

### Consequences

- Good, because each plugin has a changelog, and another plugin can depend on a range of its versions.
- Good, because no workflow needs the right to write to the repository or to open pull requests.
- Good, because a version always means the same contents, as a released tag cannot move.
- Bad, because a merged change reaches installations only with the next release, and between the merge of a release and its tag, the plugin cannot be newly installed.
