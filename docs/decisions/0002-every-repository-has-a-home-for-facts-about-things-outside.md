---
status: accepted
date: 2026-12-01
---

# Every repository has a home for facts about things outside

## Context and Problem Statement

A repository relies on what programs and services from outside do: what a tool ignores, what a service deletes.
Nobody here decides that, so it is neither a decision nor a standard, and it is no steps.
The `document` skill sent it to the tool's code, messages and tests, which are not here, so it was said wherever it was needed, often without the version it holds for or where it is from.

## Considered Options

- A folder for it, `docs/reference/`, in every repository, and for what several rely on, the one of `RemkoMolier/.github`
- Such a folder in every repository, with a note in each that relies on a fact
- No such folder
- Such a folder in one repository only

## Decision Outcome

Chosen option: "A folder for it, `docs/reference/`, in every repository, and for what several rely on, the one of `RemkoMolier/.github`", because that is the repository for the account's defaults and its base rules.
What only one repository relies on stays in it, so one change can keep it and what depends on it true.
Without such a folder, a fact that is needed twice is stated twice, often without the version it holds for, where it is from, or whether anyone tried it.
With a note in each repository, a fact that several rely on is stated several times, and can end up true in one of them only.
With one repository only, the facts of the others still have no home.
The [`document` skill](../../plugins/repo-requirements/skills/document/SKILL.md) says when a fact gets a note, and what is in it.

### Consequences

- Good, because a note leads to what depends on it, and goes when that goes; of a private repository, a public note only says that there is one.
- Bad, because a note is one more document, and nothing notices by itself when a new version makes it untrue.
- Bad, because a link into another repository does not change with it: a change there can make something untrue here without showing here.
- Bad, because a note in `RemkoMolier/.github` is public: what a private repository relies on has to fit there, and nothing there says which repository that is, or what of it depends on the note.
