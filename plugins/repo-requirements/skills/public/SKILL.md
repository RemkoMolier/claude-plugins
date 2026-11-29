---
name: public
description: The RemkoMolier GitHub account's requirements for its public repositories, on top of the minimum every repository meets, and how to see whether one meets them. Use when a RemkoMolier repository is public or is about to be made public, or when asked whether one may be.
---

# Requirements for public RemkoMolier repositories

A public repository meets the minimum requirements (the `minimum` skill) and these.
`${CLAUDE_SKILL_DIR}/requirements.md` lists them, in the same form.

## Look at a repository, and judge it

Call the `minimum` skill (`/repo-requirements:minimum`) and do as it says: read what GitHub says, look at each requirement, and start the agents when it says so.
Do it with both tiers' requirements: `${CLAUDE_SKILL_DIR}/requirements.md` and `${CLAUDE_SKILL_DIR}/../minimum/requirements.md`.

## Before a repository is made public

Making a repository public publishes it.
Do not change its visibility yourself: the user decides, and does it.

1. Have `security-officer` read the repository for what must not be published: names, addresses, hosts, devices, secrets, in its files and in its whole history.
1. Bring it up to both tiers, except P1 and the settings that only take effect on a public repository; where a requirement leaves a choice open, such as the licence, ask the user, one question at a time, with a recommendation.
1. Tell the user what to set on GitHub once it is public: P3, P6, P7 and P8, and what requirements 8, 10, 11 and 13 ask for.
1. After the switch, look again and report.
