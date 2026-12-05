# repo-requirements

My requirements for the repositories of my GitHub account, RemkoMolier, in tiers.
Each tier is a skill: its requirements, with their reasons, and how to see whether a repository meets them.

```sh
claude plugin install repo-requirements --marketplace RemkoMolier/claude-plugins --scope project
```

| Tier    | Skill                        | Applies to                                 | Status                                    |
| ------- | ---------------------------- | ------------------------------------------ | ----------------------------------------- |
| Minimum | `/repo-requirements:minimum` | every repository                           | [written](skills/minimum/requirements.md) |
| Public  | `/repo-requirements:public`  | public repositories, on top of the minimum | [written](skills/public/requirements.md)  |

The requirements build on the [OpenSSF OSPS Baseline](https://baseline.openssf.org/) (v2026.08.28), which was written with the EU Cyber Resilience Act and the NIST Secure Software Development Framework in mind.
Each requirement names the Baseline controls it covers, where there are some.

## Use it

Ask Claude in a repository whether it meets my requirements, or call a tier yourself: `/repo-requirements:minimum`, or `/repo-requirements:public` for a public repository.
Claude looks at what each requirement's "Look at" line names, and reports what it saw.
For a repository's settings, it reads GitHub with the GitHub CLI `gh`, as whoever is logged in there.
The plugin needs Claude Code 2.1.292 or newer.

An installed plugin stays as it is until it is updated: turn on automatic updates for the marketplace under `/plugin`, or run `claude plugin update repo-requirements@remkomolier --scope project`.

## Judge

Some of it nobody sees by looking.
Four agents judge that, each the requirements whose "Judged" line names it; the skills start them, and none of them changes the repository.
`build-engineer` runs the repository's own code, so it gets a copy and `scripts/isolated`, which needs [bubblewrap](https://github.com/containers/bubblewrap), and for a repository's tools mise among the system's programs.

| Agent                                                      | Asks                                                                                        |
| ---------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| [build-engineer](agents/build-engineer.md)                 | Does it work on a clean machine, at the first commit and at the next update?                |
| [open-source-maintainer](agents/open-source-maintainer.md) | Can someone from outside use it, report a problem, contribute, and legally reuse it?        |
| [security-officer](agents/security-officer.md)             | What does it let someone reach or do, and does it need that much?                           |
| [technical-writer](agents/technical-writer.md)             | Is each fact in its one home, is it true, and does each command do what the text says?      |

## Document

`/repo-requirements:document` has the taxonomy of requirement 17, the templates for decisions, standards, runbooks and reference notes, and when to write which.

## Left out

Two of the Baseline's Level 1 controls are not requirements here:

- AC-02.01, that a new collaborator's access is given by hand or is the lowest: GitHub always has the owner invite them by hand, and on a personal account there is only one kind of access to give.
- QA-04.01, a list of a project's repositories: it is for a project with several, and belongs in the README of its main one.
