# copilot-studio-skills: repo rules

Agent Skills that help a maker build agents in Microsoft Copilot Studio. These rules add to the team rules in MS-Home's `CLAUDE.md`. The rebuild ([map #24](https://github.com/matheus-sancha/copilot-studio-skills/issues/24)) may revise them.

## Where the skills run

- Copilot Studio on the web is the primary host. A skill assumes no filesystem: it never reads or writes a path, and it hands the maker a file to save instead.

## Before writing a skill

- Read [`docs/research/copilot-studio-skill-contract.md`](docs/research/copilot-studio-skill-contract.md) before you write or change any `SKILL.md`. Its size budget and naming rules are enforced silently: a skill that breaks them is skipped with no error.
- Write with the `ms-skills:skill-creator` skill.

## Packaging

- Each skill travels as one self-contained upload: a bare `.md` when it is only a `SKILL.md`, a `.zip` when it carries references or scripts.
- [`scripts/build-release.ps1`](scripts/build-release.ps1) builds the release assets. Don't build them by hand.

## How skills ask questions

- The house interview style: one question per message, with 3–4 concrete options, one marked recommended, and an escape hatch for an answer the options miss. [`skills/copilot-agent-review/SKILL.md`](skills/copilot-agent-review/SKILL.md) shows it.

## Data

- Nothing from an employer's tenant, agents or data goes into this repo: no names, screenshots, exports or examples (MS-Home team rule 3). Examples and test material are made up.
