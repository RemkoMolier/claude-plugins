---
status: accepted
date: 2026-12-01
---

# Every repository has a home for facts about things outside

## Context and Problem Statement

A repository relies on what programs and services from outside do: what a tool ignores, what a service deletes.
Nobody here decides that, so it is neither a decision nor a standard, and it is no steps.
Requirement 17 had no home for it, so it was said wherever it was needed, without the version it holds for or where it is from.

## Considered Options

- A folder for it, `docs/reference/`, in every repository
- No such folder
- Such a folder in one repository only

## Decision Outcome

Chosen option: "A folder for it, `docs/reference/`, in every repository", because a note is then in the same repository as what depends on it, so one change keeps both true or removes both.
Without such a folder, a fact that is needed twice is stated twice, and nothing says for which version it holds, where it is from, or whether anyone tried it.
With one in a single repository, the facts the others rely on still have no home there.
The [`document` skill](../../plugins/repo-requirements/skills/document/SKILL.md) says when a fact gets a note, and what is in it.

### Consequences

- Good, because what depends on a fact is found from the fact, and a note goes when that goes.
- Bad, because a note is one more document, and nothing notices by itself when a new version makes it untrue.
