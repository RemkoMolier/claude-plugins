---
status: verified
date: 2026-12-01
version: Claude Code 2.1.326
---

# Claude Code ignores an agent's unknown fields, and without tools gives it every tool

Claude Code ignores a field it does not know in an agent's front matter, and reports no error.
An agent without the field `tools` gets every tool that agents can have, Bash, Edit and Write among them.
An agent whose `tools` is misspelled gets every tool as well.
`claude plugin validate --strict` passes it, and the debug log (`claude --debug`) names the field.

## Source

- [Claude Code's documentation](https://code.claude.com/docs/en/sub-agents#supported-frontmatter-fields) says both: "Claude Code ignores a field it doesn't recognize without reporting an error", and, of `tools`, "Inherits every tool available to subagents if omitted".
- Tried with two agents of a plugin, and a local server in place of the API: for the one with `tools: Read, Grep, Glob`, Claude Code's request has these three tools, and for the one with `tool: Read, Grep, Glob` ten, Bash, Edit and Write among them.

## What depends on it

- The limits of the agents in `plugins/repo-requirements/agents/`, which [AGENTS.md](../../AGENTS.md) states.
- [The tests of the agents](../../tests/test_repo_requirements_agents.py), which compare each one's fields and tools with a list.
