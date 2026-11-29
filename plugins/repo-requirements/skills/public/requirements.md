# Requirements for public repositories

A public repository of the RemkoMolier account meets the [minimum requirements](../minimum/requirements.md) and these.
They cover the OpenSSF OSPS Baseline (v2026.08.28) Level 1 controls the minimum leaves to public repositories, and what opening a repository to everyone exposes.
Their "Look at" and "Judged" lines mean the same as there.

## P1. Public

The repository is public, and so is its history.
Requirement 11 keeps `main`'s history from being rewritten.

- **Baseline:** QA-01.01, QA-01.02.
- **Look at:** on GitHub, `repository`: `visibility`.
- **Judged:** by `security-officer`: what must not be published, in the files and in the whole history.

## P2. An open-source licence

The licence (requirement 3) is one the OSI or the FSF approves, and it covers the released software as well as the source.

- **Why:** others can use, study and change what the repository publishes, which is the point of making it public.
- **Meet it:** which licence is the owner's choice.
  If it is not decided yet for this repository, ask.
- **Baseline:** LE-02.01, LE-02.02.
- **Look at:** on GitHub, `licence`, or the text itself where it recognises none.
- **Judged:** by `open-source-maintainer`: whether it also fits what the repository copies or bundles.

## P3. Public discussion

Issues are on, so anyone can raise a problem or propose a change in public.

- **Baseline:** GV-02.01.
- **Look at:** on GitHub, `repository`: `has_issues`.
- **Judged:** by `open-source-maintainer`: whether the issue forms work for someone from outside.

## P4. Outside contributions

`README.md` or `CONTRIBUTING.md` says whether contributions from others are accepted, and if so, how.

- **Why:** someone outside who wants to help knows whether a pull request is welcome.
- **Baseline:** GV-03.01.
- **Look at:** `README.md` and `CONTRIBUTING.md`.
- **Judged:** by `open-source-maintainer`: what it says, and that every place says the same.

## P5. GitHub's runners only

Every job runs on GitHub's own runners, never on a self-hosted runner.

- **Why:** anyone can open a pull request on a public repository; on a self-hosted runner, its code would run on the owner's own machine.
- **Baseline:** BR-01.03.
- **Look at:** every `runs-on`: `ubuntu-…`, `windows-…` or `macos-…` as [GitHub names them](https://docs.github.com/en/actions/reference/runners/github-hosted-runners), in no group.
- **Judged:** by `security-officer`: what an expression or a called workflow can choose.

## P6. Secret scanning

GitHub's secret scanning and its push protection are on.

- **Why:** a secret pushed to a public repository is public at once; push protection stops the push, and scanning finds what got in before.
  Both are free for public repositories.
- **Baseline:** BR-07.01.
- **Look at:** on GitHub, `repository`, `security_and_analysis`: `secret_scanning` and `secret_scanning_push_protection` are `enabled`.
- **Judged:** by `security-officer`: secrets of a kind GitHub does not recognise.

## P7. Private vulnerability reporting

GitHub's private vulnerability reporting is on, and `SECURITY.md` points to it.

- **Why:** someone who finds a vulnerability can report it privately, rather than in a public issue that everyone can read.
- **Baseline:** VM-03.01 (Level 2).
- **Look at:** on GitHub, `private-reporting`; and what `SECURITY.md` says.
- **Judged:** by `security-officer`: that the report reaches only those it should.

## P8. Approval for pull requests from forks

Workflows on a pull request from anyone outside wait for the owner's approval, every time.

- **Why:** otherwise someone whose first pull request was accepted can run code in the repository's workflows unseen.
- **Baseline:** BR-01.03.
- **Look at:** on GitHub, `actions-forks`: `approval_policy` is `all_external_contributors`.
- **Judged:** by `security-officer`: what such a run could reach.
