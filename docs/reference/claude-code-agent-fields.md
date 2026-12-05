---
status: verified
date: 2026-12-01
version: Claude Code 2.1.326
---

# Claude Code ignores an agent's unknown fields, and does not limit an agent without tools

Claude Code ignores a field it does not know in an agent's front matter, and reports no error.
An agent whose `tools` is missing or misspelled gets the tools that Claude Code gives to agents, Agent, Bash, Edit and Write among them; in the background, which is the default, fewer than in the foreground, but these four in both.
`claude plugin validate --strict` passes such an agent, although its help says that it fails on unrecognized fields.
The debug log (`claude --debug`) names a misspelled field.

## Source

- [Claude Code's documentation](https://code.claude.com/docs/en/sub-agents#supported-frontmatter-fields): "Claude Code ignores a field it doesn't recognize without reporting an error"; of `tools`, "Inherits every tool available to subagents if omitted"; and "Background subagents run with a smaller built-in tool set than foreground subagents".
  For the debug log, it says since 2.1.296.
- Tried with three agents of a plugin, and a local server in place of the API: with `tools: Read, Grep, Glob`, Claude Code's request had these three tools, in the foreground and in the background; with `tool: Read, Grep, Glob`, and without either, 10 in the foreground and 8 in the background, by default too.
  `claude plugin validate --strict` passed all three, and the debug log named `tool`.

## What depends on it

- The limits of the agents in `plugins/repo-requirements/agents/`, which [AGENTS.md](../../AGENTS.md) states.
- [The tests of the agents](../../tests/test_repo_requirements_agents.py), which compare each one's fields and tools with a list.
