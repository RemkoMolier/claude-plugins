# Contributing

Issues from anyone are welcome.
Contributions as pull requests from others are not accepted for now: I make the changes.

Set up with [mise](https://mise.jdx.dev) (`mise install`), and check a change with `mise run check`, which runs every check in `mise.toml`; `mise run fmt` fixes what can be fixed.
The tests of `scripts/isolated` need [bubblewrap](https://github.com/containers/bubblewrap), and are skipped without it.
A change reaches `main` through a pull request whose check passed, squashed into one commit, as [merge a pull request](https://github.com/RemkoMolier/.github/blob/main/docs/runbooks/merge-a-pull-request.md) says.
Commit messages and pull request titles follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/).
[AGENTS.md](AGENTS.md) has the repository's rules, for people and agents alike.
