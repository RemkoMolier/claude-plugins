---
name: document
description: Where each kind of fact belongs in a repository of the RemkoMolier account, and how to write a decision (ADR), a standard or a runbook from its template. Use when writing or changing a document in docs/, when a choice between options is made, when a rule or a procedure is to be kept, or when asked where something should be written down.
---

# Where each fact lives

Each kind of fact has one home; anywhere else it is a link, with at most a clause naming it.
The kinds follow [Diátaxis](https://diataxis.fr/): decisions are explanation, standards reference, and runbooks how-to guides.

| Kind of fact                                                         | Home                                                         |
| -------------------------------------------------------------------- | ------------------------------------------------------------ |
| **Why:** a choice between real options, and its reasons              | a decision in `docs/decisions/`                              |
| **What:** the rules and instances that follow (tools, sizes, layout) | a standard in `docs/standards/`                              |
| **How:** the steps a person follows                                  | a runbook in `docs/runbooks/`                                |
| How, for an agent                                                    | a skill                                                      |
| Who judges                                                           | an agent                                                     |
| A rule for several repositories                                      | `RemkoMolier/.github` or a plugin, never one copy for each   |
| What every repository must have                                      | the requirements of this plugin                              |
| What a tool or an action does and refuses                            | its code, its messages and its tests                         |
| What is planned                                                      | an issue                                                     |
| What a change does, and how it was verified                          | its commit message                                           |
| A review's findings and their fixes                                  | the pull request                                             |
| What the repository is, how to start, the rules for agents           | `README.md` and `AGENTS.md`                                  |

## Which one to write

1. Is it a choice between real options?
   Ask whether it would survive swapping the tool or the procedure.
   If it would, it is a decision; if not, write the rule as a standard or the steps as a runbook.
1. A rule without an alternative is a standard only.
1. A text that mixes why, what and how is split, and the parts link to each other.
1. A folder starts with its first document.
   Write nothing for what is not there yet: no empty folder, no placeholder, no list of planned work.

## How to write it

Start from the template: [decision](templates/decision.md), [standard](templates/standard.md) or [runbook](templates/runbook.md), in `${CLAUDE_SKILL_DIR}/templates/`.
A section marked `<!-- optional -->` may be left out; leave the marks themselves out.

- **A decision** is `docs/decisions/NNNN-title.md`, numbered after the highest on `main`, in the minimal form of [MADR 4.0.0](https://github.com/adr/madr/tree/4.0.0), whose template may be used under CC0-1.0.
  Its title says what was decided, and `docs/decisions/README.md` lists it.
  On `main`, only its status and date change: a new decision supersedes it, and its status becomes `superseded by ADR-NNNN`.
- **A standard** holds rules, one a line, without their reasons, and links the decisions it puts into practice.
- **A runbook** is one numbered list under "Steps", and "Check" says how to see that it worked.
  Where stopping halfway leaves something behind, or a step cannot be undone, "If it fails" says how to go on or back.
  Every command can be pasted as written: a value that differs each time is a variable set to a real example, with a comment that says what to put there.
  A step that cannot be undone checks its target first, in a step of its own before it.
  Name a step you refer to by what it does, not by its number: numbers move, and a list that a paragraph splits starts again at 1.
  Check every command against the installed tool's own help before writing it down.
