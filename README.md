# claude-plugins

Claude Code plugins for the repositories of my GitHub account: my own plugin marketplace, named `remkomolier`.

| Plugin                                                   | What it does                                                     |
| -------------------------------------------------------- | ---------------------------------------------------------------- |
| [repo-requirements](plugins/repo-requirements/README.md) | My requirements for my repositories, with agents that judge them |

## Install and use

Install a plugin for the repository you are in, adding the marketplace on the way:

```sh
claude plugin install repo-requirements --marketplace RemkoMolier/claude-plugins --scope project
```

It gets the plugin's last release, without what was merged since.

Or, inside Claude Code, add the marketplace once, pick the plugin from it, and choose the scope in the panel that opens:

```text
/plugin marketplace add RemkoMolier/claude-plugins
/plugin install repo-requirements@remkomolier
```

Each plugin's README says how to use it.

## Problems and ideas

Report a defect or propose a change in an [issue](https://github.com/RemkoMolier/claude-plugins/issues).
Report vulnerabilities privately, as [SECURITY.md](SECURITY.md) says.
I read every report and answer as soon as I can; these are personal projects, without a deadline.
[CONTRIBUTING.md](CONTRIBUTING.md) says whether contributions are welcome, and how a change is made.

## Layout

- `.claude-plugin/marketplace.json` lists the plugins, each with its last release.
- `plugins/.claude-plugin/marketplace.json` lists them as they are in the working tree, for work on this repository: its `.claude/settings.json` registers it.
- `plugins/<name>/` holds one plugin, with its manifest in `.claude-plugin/plugin.json`.
- `tests/` holds the tests of the marketplace, the agents, the reference notes and the plugins' scripts.
- `docs/` holds the decisions, the runbooks, such as how a plugin is released, and the reference: what programs and services from outside do.

## Licence

[MIT](LICENSE).
