# Working in this repository

The plugin marketplace of the RemkoMolier GitHub account.
[README.md](README.md) says what is in it and how it is laid out.

- **Check every change** with `mise run check`; it must pass before a change is proposed.
- **Plugin versions** are raised from the commit messages by [a release](docs/runbooks/release-a-plugin.md), never by hand, so a message says what a change does to whoever uses the plugin.
- **repo-requirements:** a requirement says what it asks for, what to look at, and which agent in `agents/` judges it, and where it is not plain, why and how to meet it, all in `skills/*/requirements.md`.
  "Look at" names what shows it: a file and what has to be in it, a command that only reads, or a setting with the name GitHub gives it.
- **This repository uses its own plugins** from the working tree, as `.claude/settings.json` says, through a marketplace of their own in `plugins/`: a change works from the next session or `/reload-plugins`.
  In a git worktree, Claude Code still takes the main checkout's: start it there with `claude --plugin-dir plugins/repo-requirements`.
  A checkout of someone else's pull request brings its own plugins along: look at it before starting Claude Code in it.
- **A miss becomes a question:** when a real problem turns up that an agent should have found, the change that fixes it adds the question that would have found it, stated generally, to that agent.
- **Documents** are in `docs/`, and their Markdown follows [the account's standard](https://github.com/RemkoMolier/.github/blob/main/docs/standards/markdown.md), which `mise run fmt` applies.
- **Agents** judge and report, and what they run from a repository goes through `scripts/isolated`.
  The tests list the tools of each, as [a misspelled `tools` takes an agent's limits away, unnoticed](docs/reference/claude-code-agent-fields.md).
  Not editing is an instruction to those with Bash, not a limit: Bash can write.
- **This repository meets its own requirements:** `/repo-requirements:public` shows where it stands.
- **Commits** follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/): `type(scope): description`, such as `fix(skills): look at the tasks the check runs`.
  `mise run check` checks the whole history with cocogitto.
- **GitHub settings** (rulesets, security settings, visibility) are not changed by an agent: say what to set, and let me do it.
- **Pull requests** reach `main` as one squashed commit, which GitHub signs and whose message is the pull request's title: it follows Conventional Commits, and cannot be corrected later ([merge a pull request](https://github.com/RemkoMolier/.github/blob/main/docs/runbooks/merge-a-pull-request.md)).
  Commits on a branch need no signature, and an agent's have none (`git commit --no-gpg-sign`).
