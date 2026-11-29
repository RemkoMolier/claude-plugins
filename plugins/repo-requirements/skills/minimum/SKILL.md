---
name: minimum
description: The RemkoMolier GitHub account's minimum requirements for every repository of it, and how to see whether one meets them. Use when creating a repository on the RemkoMolier account, when setting one up or reviewing it, or when asked whether a repository meets the account's requirements.
---

# Minimum requirements for RemkoMolier repositories

Every repository of the RemkoMolier account meets these requirements from its first commit.
`${CLAUDE_SKILL_DIR}/requirements.md` lists all eighteen: what each asks for and why, how to meet it, what to look at, and the OpenSSF Baseline controls it covers, where there are some.
Read it before judging a repository, or changing one to meet them.

## Read what GitHub says

For a repository that is on GitHub, from inside it.
It only reads, with the login of `gh`, and puts the answers into a new folder, whose path it prints.

```sh
FOLDER=$(mktemp -d)
ask() { gh api --paginate "repos/{owner}/{repo}$2" --jq "${3-.}" > "$FOLDER/$1.txt" 2>&1 && echo "(answered)" >> "$FOLDER/$1.txt"; }
ask repository "" '{full_name, visibility, default_branch, has_issues, permissions, security_and_analysis, allow_squash_merge,
  allow_merge_commit, allow_rebase_merge, squash_merge_commit_title, squash_merge_commit_message}'
ask rules-of-main /rules/branches/main
ask rulesets /rulesets
ask actions /actions/permissions
ask actions-token /actions/permissions/workflow
ask actions-forks /actions/permissions/fork-pr-contributor-approval
ask dependabot-alerts /vulnerability-alerts
ask dependabot-updates /automated-security-fixes
ask private-reporting /private-vulnerability-reporting
ask immutable-releases /immutable-releases
ask licence /license .license
ask tags /tags '.[].name'
ask releases /releases '.[] | "\(.tag_name) draft=\(.draft)"'
gh api "repos/{owner}/{repo}/commits?sha=main&per_page=100" --jq '.[] | "\(.sha) \(.commit.verification.verified)"' > "$FOLDER/signatures.txt" 2>&1
gh api --paginate "repos/{owner}/{repo}/rulesets" --jq '.[].id' 2> /dev/null | grep -E '^[0-9]+$' | while read -r id; do ask "ruleset-$id" "/rulesets/$id"; done
gh api "repos/{owner}/{repo}/issues?state=all&creator=renovate%5Bbot%5D&per_page=1" --jq '.[].title' > "$FOLDER/renovate.txt" 2>&1
echo "$FOLDER"
```

`full_name` in `repository.txt` has to be this repository, as a clone can know several.
"(answered)" alone means yes for `dependabot-alerts`, and none for `tags`, `releases` and `renovate`.
A 403 that asks to upgrade means that GitHub's plan does not offer it for a private repository.
A 404 is the answer for what is off, and also for what the login may not see: it only means off if `permissions.admin` in `repository.txt` is true.

## Look at each requirement

Go through the requirements one by one, do what the "Look at" line says, and report each as one of these:

- `PASS`, with what you saw: the line and its file, or the setting.
- `FAIL`, with the same, and what is missing.
- `UNKNOWN`, with the reason: GitHub does not show something to this login, or you could not tell.
- `N/A`, with the reason: it asks nothing here, such as 13 without releases, 17 without documents, or a ruleset that GitHub's plan does not offer.

A new repository is looked at before its first `git add`, so the commands also list what is not tracked yet.

Never report `PASS` for what you did not look at, and never from memory or from what a document claims about itself.

## Judge what looking does not show

Whether what is there is enough is for the agents that the requirements' "Judged" lines name.
Start them for a new repository, before one is made public, or when the user asks; start only those whose requirements the repository or the change touches, all at once.
Each starts new to the work: brief it with the repository or change, the paths below, and nothing you concluded yourself.

- The requirements: `${CLAUDE_SKILL_DIR}/requirements.md`, and for `technical-writer` the taxonomy, `${CLAUDE_SKILL_DIR}/../document/SKILL.md`.
- For `build-engineer`, a new temporary folder with a clean copy of the repository in a folder of its own (`git ls-files --cached --others --exclude-standard`, not the whole folder, which has what git ignores), and the only way to run anything from it: `${CLAUDE_PLUGIN_ROOT}/scripts/isolated <folder> <command>`, with the folder that holds the copy.
  It keeps the repository's code away from the user's files, keys and logins, but not from the network.
  What someone else wrote runs there only on the user's yes.
- For `security-officer`, the folder with what GitHub says, and in it the output of `git log --all -m -p --format=fuller` and of `git for-each-ref --format='%(refname) %(contents)' refs/tags`, and what files that are not plain text hold, such as the addresses that `gpg --show-keys` lists for a public key, as it runs nothing itself.
- For `technical-writer` and `security-officer`, the paths of the account's other repositories that are cloned on this computer, to compare and not to judge.

Report what you saw and the agents' findings separately, with each finding's evidence.
What an agent asks without evidence is a question to the user, not a finding.

## Bring a repository up to the minimum

1. Look at each requirement, as above.
1. Meet each one that fails in the repository, the smallest way that satisfies it.
   Where a requirement leaves a choice open, such as the licence terms, ask the user, one question at a time, with a recommendation.
1. The settings that requirements 8, 10, 11, 13 and 18 ask for are on GitHub.
   Do not change them yourself: tell the user what to set.
1. Look again, and report what passes, what fails and what is unknown.
