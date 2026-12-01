# Minimum requirements

Every repository of the RemkoMolier account on GitHub meets these from its first commit, except where one names a limit of GitHub's plan.
Each names the [OpenSSF OSPS Baseline](https://baseline.openssf.org/) (v2026.08.28) controls it meets, where there is one.
Each "Look at" line says what shows whether it is met, and the agent each "Judged" line names judges what nobody sees by looking.
"On GitHub" means what the `minimum` skill reads there.

## Every repository

### 1. README

`README.md` says what the repository is for.
It, or `CONTRIBUTING.md`, says how to set it up and build it from source, with the tools and dependencies that takes; how to run its checks (`mise run check`); and how changes are made: through a pull request, and what a change needs before it is accepted.

- **Why:** anyone, person or agent, can start from the repository alone; GitHub shows `CONTRIBUTING.md` to whoever opens a pull request.
- **Baseline:** GV-03.01, GV-03.02, DO-07.01.
- **Look at:** `README.md` and `CONTRIBUTING.md`: each of these points, and `mise run check` by its name.
- **Judged:** by `technical-writer`: the rest.

### 2. AGENTS.md

`AGENTS.md` tells an AI agent what it needs to work in the repository: its own rules, and where they are written down.

- **Why:** agents read the repository's rules before they change it.
  Claude Code loads `AGENTS.md` itself when there is no `CLAUDE.md`, so no `CLAUDE.md` is needed; one that is there has to bring it in with a line `@AGENTS.md`, or be a link to it.
  A `CLAUDE.local.md`, or a `CLAUDE.md` in a folder above, keeps it out too, on the computer that has it.
- **Look at:** `AGENTS.md`; and beside it, `CLAUDE.md` or `.claude/CLAUDE.md` if there is one, and that there is no `CLAUDE.local.md`.
- **Judged:** by `technical-writer`: the rest.

### 3. LICENSE

A `LICENSE` file (or `COPYING`, or a `LICENSES/` folder) states the terms under which the code may be used.

- **Why:** everyone who receives the code, including contributors and the authors of code it builds on, knows what may be done with it.
- **Meet it:** which terms is the owner's choice.
  If they are not decided yet for this repository, ask.
- **Baseline:** LE-03.01.
- **Look at:** whether the file or the folder is there.
- **Judged:** by `open-source-maintainer`: whether the terms cover what is in the repository, with what it copies from others.

### 4. SECURITY.md

`SECURITY.md` (at the root, in `.github/` or in `docs/`) names whom to contact about a vulnerability.

- **Why:** someone who finds a vulnerability knows where to report it, rather than in a public issue.
- **Baseline:** VM-02.01.
- **Look at:** the file, and whom it names; one that the account's `.github` repository lends does not count, as it speaks of no repository in particular.
- **Judged:** by `technical-writer`: that it reaches someone, for this repository.

### 5. Declared and locked dependencies

`mise.toml` pins an exact version of every tool the repository uses, and the committed `mise.lock` locks them.
The code's own direct dependencies are declared in their package manager's manifest, with its lock file committed: for example `pyproject.toml` with `uv.lock`, or `idf_component.yml` with `dependencies.lock`.
What a repository takes from itself is named by its path, without a version, such as `uses: ./action` in a workflow: it is what the same commit has.
In a monorepo whose components name each other as dependencies in their manifests, those name the version as for any other dependency.

- **Why:** every clone, every developer and CI builds with the same versions, and the list of what the code depends on is in the repository.
- **Meet it:** `mise lock` writes `mise.lock`.
  What only CI's computer needs, such as a package of its system for a test, is outside of this.
- **Baseline:** QA-02.01, BR-05.01.
- **Look at:** each tool in `mise.toml` is an exact version, the same as in `mise.lock`; no other file configures mise, in no folder (`git ls-files --cached --others --exclude-standard | grep -E '(^|[/.])mise|tool-versions'`); no task brings tools of its own; each manifest that declares dependencies has its lock file.
- **Judged:** by `build-engineer`: whether a clean clone builds with these versions.
  By `security-officer`: where each is fetched from.

### 6. One check

`mise run check` runs every check of the repository, including its tests and a secret scan, and passes.

- **Why:** one command says whether a change is acceptable, the same on every machine and in CI; and a secret committed by mistake is found when the check runs, at the latest in CI.
- **Meet it:** the account's secret scanner is [gitleaks](https://github.com/gitleaks/gitleaks), pinned in `mise.toml`: `gitleaks git` for the history, `gitleaks dir .` for the files.
- **Baseline:** BR-07.01, QA-06.01.
- **Look at:** the `check` task and the tasks it runs: `gitleaks git` without options that look at a part (`--log-opts`, `--pre-commit`) or take its failure back (`--exit-code`), `gitleaks dir .`, and nothing that hides a failure, such as a pipe, `||`, `&&` with more lines after it, `&`, `$(…)`, `sources`, `shell`, or a script of its own (a file, or a text that starts with `#!`) without `set -e`, as mise stops nothing there.
- **Judged:** by `build-engineer`: whether it passes in a clean copy, and what it and its tests would not notice.

### 7. The check runs in CI

A GitHub Actions workflow runs `mise run check` on every pull request and on every push to `main`.

- **Why:** no change is accepted without the check having passed on it.
- **Meet it:** copy `check.yml` from the workflows of `RemkoMolier/.github`.
- **Baseline:** QA-06.01.
- **Look at:** the workflow: `pull_request` and `push` for `main`, without a filter on branches, paths or types that leaves changes out (`types` has at least `opened` and `synchronize`); `fetch-depth: 0` for the checkout, as gitleaks and cocogitto look at the history; a step that runs `mise run check` and nothing else; no `if` and no `continue-on-error` on it or its job; and no `needs`, as GitHub takes a check that was skipped for one that passed.
  Only files directly in `.github/workflows/` count.
- **Judged:** by `build-engineer`: whether a condition or a step lets the job pass without the check.

### 8. Safe workflows

Every workflow declares `permissions:` at its top with the least it needs, the repository's default token permission is read-only, and workflows may not create or approve pull requests.
Every action is pinned to a full commit SHA, and GitHub enforces it.
No workflow runs a pull request's code with secrets or a write token, so there is no `pull_request_target`.
Text from an event that anyone can write, such as titles, bodies and branch names, reaches a script only through an environment variable, never inline as `${{ … }}`.

- **Why:** a workflow is code that runs with the repository's credentials; these are the usual ways it gets taken over.
- **Meet it:** besides writing the workflows this way, check them with [jactionlint](https://jactionlint.jdx.dev), which uses [shellcheck](https://github.com/koalaman/shellcheck) for their scripts, and audit them with [zizmor](https://docs.zizmor.sh).
  Pin all three in `mise.toml`, and run `jactionlint --profile correctness` and `zizmor .` in the check task.
- **Baseline:** BR-01.01, BR-01.03, AC-04.01.
- **Look at:** jactionlint, shellcheck and zizmor are pinned, and `jactionlint --profile correctness` and `zizmor .` in the check task, as they find all of the above; what they let pass: a workflow without `permissions:` at its top whose jobs have their own, `permissions: write-all`, and Docker images without a digest (`@sha256:…`), as `container`, in `services`, as `uses: docker://…` and in the repository's own actions.
  On GitHub, `actions-token`: `default_workflow_permissions` is `read` and `can_approve_pull_request_reviews` `false`; `actions`: `sha_pinning_required` is `true`.
- **Judged:** by `security-officer`: whether each permission and secret is needed where it is given, and what zizmor's configuration or a comment keeps it from finding.

### 9. No binaries

The repository holds no generated executables, and no binary files that cannot be reviewed: firmware images, archives, libraries, object files.
Images, fonts and PDFs are allowed.

- **Why:** a reviewer can see every change; build output is built, not committed.
- **Baseline:** QA-05.01, QA-05.02.
- **Look at:** `git ls-files --eol --cached --others --exclude-standard | grep -E '^i/-text|w/-text'` lists the files that are not text; a file kept in Git LFS is none either.
- **Judged:** by `security-officer`: generated or copied code that nobody could review.

### 10. Proposed updates

Renovate proposes updates for the repository's dependencies, and Dependabot alerts about known vulnerabilities without opening pull requests of its own: the repository's `renovate.json` extends the account's Renovate standard, `local>RemkoMolier/.github`, kept in `default.json` of the account's `.github` repository.
The standard proposes a version once it has been out for 7 days, and a fix for what GitHub alerts about at once.

- **Why:** pinned versions grow old, and security fixes arrive as updates; a vulnerability without a fixed version only shows as an alert.
  A bad or tampered release usually shows within days, to whoever took it first.

- **Meet it:** [Renovate](https://docs.renovatebot.com) runs as a GitHub App on the repositories it is installed on.
  Renovate also updates the tools in `mise.toml` and `mise.lock`, which Dependabot does not.
  A version in a workflow that Renovate cannot find by itself gets a comment on the line before: `# renovate: datasource=<datasource> depName=<name>`, with `extractVersion=<regex>` where the tag has more than the version.
  A repository's `renovate.json`:

  ```json
  {
    "$schema": "https://docs.renovatebot.com/renovate-schema.json",
    "extends": ["local>RemkoMolier/.github"]
  }
  ```

- **Look at:** `renovate.json`, that Renovate has opened an issue or a pull request in the repository, and that there is no `.github/dependabot.yml`, with which Dependabot opens pull requests too.
  On GitHub: `dependabot-alerts` is answered, and `dependabot-updates` says `enabled` `false`.

- **Judged:** by `build-engineer`: whether Renovate finds every pinned version, and whether every rule matches something.

### 11. Protected main

`main` changes only through pull requests, which the forge squashes into one signed commit once the check has passed on them, brought up to date with `main`.
Every commit on `main` is signed; other branches may hold unsigned ones.
On GitHub, a ruleset on `main` requires a pull request, allows nothing but a squash, requires a linear history and the check, on an up-to-date branch and reported by GitHub Actions and nobody else, and blocks force pushes and deletion; nobody may bypass it.
"Squash and merge" is the only merge method that is on, and the message it proposes is the pull request's title, without a description.

- **Why:** what reaches `main` is signed and was checked as it is there, and nobody needs a key for it ([decision 0001](https://github.com/RemkoMolier/.github/blob/main/docs/decisions/0001-main-changes-only-through-squashed-pull-requests.md)).
- **Meet it:** sign the first commit, which comes before the ruleset, and merge the others as [merge a pull request](https://github.com/RemkoMolier/.github/blob/main/docs/runbooks/merge-a-pull-request.md) says.
  The ruleset does not require signed commits: that rule also looks at a pull request's own commits, and [can block the squash](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets#require-signed-commits) of unsigned ones, whereas GitHub signs every squash.
  The title is all that CI can test before the merge, and GitHub lets whoever merges write another message, so the runbook gives the merge the title, with the pull request's number.
  The ruleset does not require an approval: an approval by someone other than the author is a Level 3 control (QA-07.01), and with one person making the changes, there is no one else to approve.
  GitHub offers rulesets on private repositories only on a paid plan, such as Pro.
- **Baseline:** AC-03.01, AC-03.02, QA-03.01.
- **Look at:** on GitHub, `rules-of-main`: `pull_request` with `allowed_merge_methods` `["squash"]`, `required_linear_history`, `non_fast_forward`, `deletion`, and `required_status_checks` that names the job which runs `mise run check`, with `integration_id` 15368 (GitHub Actions) and `strict_required_status_checks_policy`.
  `bypass_actors` of each ruleset is empty; GitHub shows it only to those who may change the ruleset.
  No other job has the name of the required one.
  `repository`: `allow_squash_merge` alone, `squash_merge_commit_title` `PR_TITLE`, `squash_merge_commit_message` `BLANK`.
  `signatures`: the last 100 commits on `main` are verified.
- **Judged:** by `security-officer`: who can still change `main` without the check.

### 12. HTTPS links

Every link the repository gives as an official place, such as its documentation, downloads or contacts, uses `https://`.
Local addresses such as `localhost` are exempt, and so are examples (`example.org`) and names that are written as an address and looked up nowhere, such as a JSON Schema's.

- **Why:** what people fetch from those places cannot be changed on the way.
- **Baseline:** BR-03.01, BR-03.02.
- **Look at:** `git grep -nI --untracked 'http://'`.
- **Judged:** by `security-officer`: places given in other files or other ways.

### 13. Releases

When the repository makes releases (tags or GitHub releases), its documentation includes a user guide for the basic functionality and how to report a defect, and every release includes the licence.
A released version never changes: a ruleset keeps the tags of full versions, `v*.*.*` and `*--v*.*.*`, from being moved or deleted, another one keeps branches from having their names, and GitHub's immutable releases are on.
A short tag, such as `v1`, may move.

- **Why:** someone using a release can use it, can tell the authors when it does not work, and still gets tomorrow what they checked today.
  Git takes a branch before a tag of the same name, so whoever can push a branch could otherwise replace a release for everyone who installs it by its name.
- **Baseline:** DO-01.01, DO-02.01, LE-03.02.
- **Look at:** whether there are tags or releases, here or on GitHub; if so, that `README.md` says how to report a defect, that the licence is committed, and that every release's tag is a full version's.
  On GitHub: active rulesets whose `bypass_actors` is empty and whose patterns leave out no version, still to come ones included: one for tags with `update` and `deletion`, one for branches with `creation` and `update`, for `v*.*.*` and `*--v*.*.*` each; and `immutable-releases` says `enabled` `true`.
- **Judged:** by `build-engineer`: what a release holds, and whether a bad one can be taken back.
  By `technical-writer`: the user guide.

### 14. The Markdown standard

The repository's Markdown follows the account's Markdown standard, described in `docs/standards/markdown.md` of `RemkoMolier/.github`: an exact copy of that repository's `.rumdl.toml` at the root, rumdl pinned in `mise.toml`, and `rumdl check .` in `mise run check`.
Its links lead somewhere: rumdl sees to those within the repository, and lychee, in a job of its own on every pull request and once a week, to those into other repositories and sites.

- **Why:** every repository's documents read the same way, and a change to one shows up in review as exactly the sentences that changed.
- **Meet it:** copy `.rumdl.toml` from `RemkoMolier/.github`; add rumdl to `mise.toml`, `rumdl check .` to the check task, and a `fmt` task that runs `rumdl fmt .`; then run `mise run fmt`.
  Pin lychee, add a `links` task that runs it, and copy `links.yml` from the workflows of `RemkoMolier/.github`.
  That job is not required: another site can fail without a change here, and would then block every merge.
  In a public repository, GitHub stops a schedule after 60 days without a change.
- **Look at:** `.rumdl.toml` is the one of `RemkoMolier/.github` (`gh api repos/RemkoMolier/.github/contents/.rumdl.toml -H 'Accept: application/vnd.github.raw' | diff - .rumdl.toml`); rumdl is pinned and in the check task; lychee is pinned, the `links` task runs it, and a workflow runs that on pull requests and on a schedule.
- **Judged:** by `technical-writer`: that the documents are written for their readers.
  That links lead to what their text says.

### 15. Conventional Commits

Every commit message, and every pull request's title, follows [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/): `type: description` or `type(scope): description`, for example `fix(skills): name the files that are not committed yet`.
Merge commits, which GitHub writes itself, are exempt.

- **Why:** the history says what kind of change each commit is, and release tools derive changelogs and version numbers from it.
- **Meet it:** [cocogitto](https://github.com/cocogitto/cocogitto).
  Pin `cocogitto` in `mise.toml`, add a `cog.toml` with `ignore_merge_commits = true`, and add `cog check` to the check task.
  A repository without commits has nothing to check, and `cog check` fails there, so the task runs it only once there is a first commit: `if git rev-parse --verify -q HEAD >/dev/null; then cog check; fi`.
  A title becomes the message of the squashed commit, so the job that runs `mise run check` also runs `cog verify` on it, for pull requests, and again when one is edited (`types: [opened, synchronize, reopened, edited]`).
  Besides, it refuses a title that starts with `Merge`, which `cog verify` takes for a merge commit and lets through, or not with a letter, as it ignores spaces, and sets git's `user.name` and `user.email`, without which `cog verify` crashes.
  GitHub's button for a revert writes a title and a commit that are no Conventional Commits: revert with `git revert --no-commit` and a message of the type `revert`.
  Where versions come from the messages, `cog.toml` has to say that a revert raises one (`[commit_types]`, `bump_patch = true`), or it reaches nobody.
- **Look at:** cocogitto is pinned, `cog.toml` ignores merge commits, the check task runs `cog check`, and the job that runs `mise run check` verifies the title as above, in a workflow that also runs on `edited`.
- **Judged:** by `build-engineer`: whether any way into `main`, the first commit included, can put a message there that the check then fails on for good.

### 16. Claude Code knows the account's plugins

`.claude/settings.json` registers the account's plugin marketplace, `RemkoMolier/claude-plugins` on GitHub, with automatic updates, and enables `repo-requirements@remkomolier`.
`.claude/settings.local.json`, which holds each person's own settings, is ignored by git.

- **Why:** whoever works in the repository with Claude Code, person or agent, can use the account's requirements and gets every change to them.
  It is for this repository, not for everything its owner does: a plugin enabled here still has to be installed once in each clone, from inside it, with `claude plugin install repo-requirements --marketplace RemkoMolier/claude-plugins --scope project`.

- **Meet it:**

  ```json
  {
    "$schema": "https://json.schemastore.org/claude-code-settings.json",
    "extraKnownMarketplaces": {
      "remkomolier": {
        "source": { "source": "github", "repo": "RemkoMolier/claude-plugins" },
        "autoUpdate": true
      }
    },
    "enabledPlugins": { "repo-requirements@remkomolier": true }
  }
  ```

  The repository that has the plugin takes it from itself, without a version or an installation ([requirement 5](#5-declared-and-locked-dependencies)): its settings register a folder of its own as a marketplace, whose name is not the published one's and whose entries are relative paths.

  ```json
  {
    "extraKnownMarketplaces": {
      "remkomolier-local": { "source": { "source": "directory", "path": "./plugins" } }
    },
    "enabledPlugins": { "repo-requirements@remkomolier-local": true }
  }
  ```

- **Look at:** `.claude/settings.json`: the marketplace's source and `autoUpdate`, or a folder of the repository that has the plugin, and the enabled plugin; `git check-ignore -v .claude/settings.local.json` names a `.gitignore` of the repository.

- **Judged:** by `build-engineer`: whether the plugin loads for someone who clones the repository.
  By `security-officer`: what else the committed settings run or allow.

### 17. Documents have one home

Each kind of fact has one home, as the `document` skill says, and the documents in `docs/` are decisions, standards, runbooks or reference notes, each from its template.
Shell commands in Markdown can be pasted as written: no placeholder that the shell would read as something else, such as a redirection.
A repository without documents needs none.

- **Why:** a fact stated twice ends up true in one place only, and a command that cannot be run as written is run wrongly.
- **Meet it:** the [`document` skill](../document/SKILL.md) has the taxonomy, the templates, and when to write which.
  What a repository already says about a program or service from outside gets its reference note when that text is next changed.
- **Look at:** the Markdown files in `docs/` are in `decisions/`, `standards/`, `runbooks/` or `reference/`, with their template's sections; decisions are named and numbered without a gap, have a status and a date, and are in the index, `docs/decisions/README.md`, which has no template; a runbook's steps are numbered; a reference note has a status (`verified` or `reported`), a date, a version, a source and what depends on it, and none of them is empty; `bash -n` takes every `sh` and `bash` block, and none has a placeholder in angle brackets that the shell would read.
- **Judged:** by `technical-writer`: that each fact is in its home, and that each command does what the text says.
  By `build-engineer`: that a runbook can be followed, and gone on with after it stopped.

### 18. Two-factor authentication

The account that owns the repository uses two-factor authentication, with at least two security keys, and its recovery codes are kept apart from them.
Each key and login that the account's repositories depend on has written steps for when it is lost, stolen, leaked or expired.

- **Why:** whoever can sign in as the owner can change every setting these requirements ask for.
- **Baseline:** AC-01.01.
- **Look at:** nothing shows it: ask the owner, and look whether the steps are written.
- **Judged:** by `security-officer`: whether the steps are there and still work; for the rest it asks the owner, as nothing in the repository shows it.
