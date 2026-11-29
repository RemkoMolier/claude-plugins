# Release a plugin

The owner does this when merged changes to a plugin should reach its installations.

## Before you start

- The signing key is at hand, and git signs tags by the user's own configuration: `claude plugin tag` ignores the repository's.

  ```sh
  git config --global tag.gpgsign
  ```

- Released versions cannot change: a ruleset keeps their tags, another one keeps branches from having their names, and immutable releases are on ([requirement 13](../../plugins/repo-requirements/skills/minimum/requirements.md#13-releases)).

  ```sh
  gh api "repos/{owner}/{repo}/rulesets" --jq '.[] | "\(.target) \(.name) \(.enforcement)"'
  gh api "repos/{owner}/{repo}/immutable-releases" --jq .enabled
  ```

- The first release of a plugin has nothing to raise: leave out the first two steps, and start with the third, "Go on at once".

## Steps

1. Raise the version of every plugin that changed, and the tag its marketplace entry names, on a new branch.

   ```sh
   BRANCH="chore/release-$(date +%F-%H%M)"
   git fetch --tags origin &&
     git switch -c "$BRANCH" origin/main &&
     mise exec -- cog bump --auto &&
     git log --stat origin/main..HEAD
   ```

   If it shows no commit, no change since the last release asks for one: only a `feat`, a `fix` or a `revert` does.
   Until a plugin is at 1.0.0, a breaking change is written `feat!`, which raises the minor version; cocogitto passes over `refactor!` or `docs!` then.

1. Open a pull request with that commit, and merge it as [merge a pull request](https://github.com/RemkoMolier/.github/blob/main/docs/runbooks/merge-a-pull-request.md) says.

   ```sh
   git push -u origin "$BRANCH" && gh pr create --fill
   ```

   If `main` has moved (`BEHIND`), do not bring this pull request up to date: its version and changelog would not know what was merged meanwhile.
   Close it, delete its branch, and start again with the first step.

1. Go on at once: from the merge until the tag is pushed, the plugin cannot be installed.
   Look at what would be tagged: the commit on `main` that raised the plugin's version, even if others followed, and the version in it.

   ```sh
   unset SIGNED TAG
   PLUGIN=repo-requirements  # the plugin's folder in plugins/
   git fetch origin &&
     git switch --detach "$(git log -1 --format=%H -G'"version": ' origin/main -- "plugins/$PLUGIN/.claude-plugin/plugin.json")" &&
     git log -1 --oneline
   mise exec -- claude plugin tag --dry-run "plugins/$PLUGIN"
   ```

1. Tag it, and see that the tag is signed, and that `tagger` shows no address but GitHub's noreply one.
   A tag that was pushed can be neither moved nor deleted, so see first that GitHub has none of that name; `ls-remote` prints nothing then.

   ```sh
   git ls-remote origin "$PLUGIN--v$(git show HEAD:"plugins/$PLUGIN/.claude-plugin/plugin.json" | sed -n 's/^  "version": "\(.*\)",$/\1/p')"
   mise exec -- claude plugin tag "plugins/$PLUGIN" &&
     TAG=$(git describe --exact-match --match "$PLUGIN--v*") &&
     git tag -v "$TAG" && grep -F "\"$TAG\"" .claude-plugin/marketplace.json && SIGNED="$TAG"
   ```

1. Push that one tag, and go back to `main`.

   ```sh
   git push origin "refs/tags/${SIGNED:?the tag is not signed, or not what the marketplace names}" && git switch main
   ```

## Check

- The tag is on GitHub:

  ```sh
  git ls-remote --tags origin "$TAG"
  ```

- A fresh installation gets this version; it uses a configuration of its own, in a folder whose path it prints and that can be deleted afterwards:

  ```sh
  (
    CLAUDE_CONFIG_DIR="$(mktemp -d)" && export CLAUDE_CONFIG_DIR && echo "$CLAUDE_CONFIG_DIR" &&
      cd "$CLAUDE_CONFIG_DIR" &&
      claude plugin install "$PLUGIN" --marketplace RemkoMolier/claude-plugins &&
      claude plugin list
  )
  ```

## If it fails

- **`cog bump` stopped halfway:** put back what it changed (`git restore --staged --worktree .`), and the changelog if it is new (`git status` shows it), before anything else.
- **Before the merge:** close the pull request and delete its branch; nothing has reached anyone.
- **Merged, but the tag is not on GitHub:** the plugin cannot be installed until it is.
  Go on where the steps say "Go on at once", as often as needed, also later or on another computer; a local tag that does not fit can go (`git tag -d`), as nobody has it.
  Do not raise the version again: it would be the same one, a second time in the changelog.
- **The release is bad:** its tag stays.
  Revert the change in a pull request with a `revert` message, and release that: it gets the next version, and reaches every installation as any other.
