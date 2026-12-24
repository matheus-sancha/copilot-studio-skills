# copilot-studio-skills

Four Agent Skills that help you design, build and test a Microsoft Copilot Studio agent that can carry out a complex task, such as reviewing hundreds of pages of engineering documents. They also plan any workflow or app the agent needs, and hand you a brief and steps to build it in Microsoft's designer.

You upload them to the agent you are building, work through them, and delete them before you publish. They are build tools, not part of the finished agent.

## Requirements

An agent on the **Microsoft Copilot harness** (earlier called the GitHub Copilot harness). Skills are not supported on the standard harness or the Copilot chat harness. What the harness is called in the create-agent flow today is worth a check in your tenant: the name has changed once already.

Building, testing and evaluating agents on this harness consumes Copilot Credits.

## Download

| Skill | What it does | |
|---|---|---|
| `copilot-studio-router` | Sorts your need into an agent, a workflow, an app or a mix, starts `agent-plan.md`, and names the next skill | [Download](https://github.com/matheus-sancha/copilot-studio-skills/releases/latest/download/copilot-studio-router.zip) |
| `copilot-studio-plan` | Interviews you one question at a time and designs the whole agent: instructions, skills, tools, knowledge, connected agents, triggers, model, memory, and how a large task is split. Writes a build brief for each workflow or app | [Download](https://github.com/matheus-sancha/copilot-studio-skills/releases/latest/download/copilot-studio-plan.zip) |
| `copilot-studio-build` | Writes the instructions and each custom skill, packages an existing skill you supply, and writes the install steps for every part and the designer steps for each workflow or app | [Download](https://github.com/matheus-sancha/copilot-studio-skills/releases/latest/download/copilot-studio-build.zip) |
| `copilot-studio-evaluate` | Writes an evaluation set, reads the results you paste back, proposes fixes tied to the failures, and repeats until the agent passes | [Download](https://github.com/matheus-sancha/copilot-studio-skills/releases/latest/download/copilot-studio-evaluate.md) |

All releases: [Releases](https://github.com/matheus-sancha/copilot-studio-skills/releases).

## Install

1. Open your agent in Copilot Studio.
2. **Build** tab > **Skills** > **Add skill** > **Upload a skill**.
3. Drop in the file. Repeat for all four.

Three of them are a `.zip`, because they carry reference files (the blank plan, step guides) or a script, and only a `.zip` brings those along. `copilot-studio-evaluate` is a single `.md`. Copilot Studio accepts both. Keep the `.zip` files: they are the copy you re-upload.

**A skill you upload does not reach a conversation that is already running.** Start a new chat after installing these four, and after any upload later. A skill that is installed but not yet active looks exactly like one that failed to install. Every skill reminds you of this when it hands you something to upload.

## How to use them

Skills activate on what you ask for, not on their filename. Start in the **Preview** tab and describe what you need:

> I need something that reviews our supplier specifications against the project requirements. Where do I start?

`copilot-studio-router` answers. It works out whether you need an agent, a workflow, an app or a mix, writes that into a new `agent-plan.md`, and tells you which skill to ask next and what to type. From then on each skill ends the same way: it hands you the newest `agent-plan.md` and names the next step.

The usual path is:

1. **Router:** what kind of thing this is, and the parts of a mix.
2. **Plan:** an interview, one numbered question at a time, each with three or four options and one recommended. It asks for sample inputs or a finished example output once, and keeps going until a builder who never met you could build the agent from the file alone. A task too large for one conversation (for example 1,000 pages) gets a split: the unit of work, where each unit's results are kept, and how the next conversation picks up.
3. **Build:** the files to upload or paste (`instructions.md`, each custom skill as a `.md` or `.zip`), `install-steps.md` with a numbered section per part, and `build-brief-<name>.md` for each workflow or app. It can also package an existing skill, such as a STEP-file reader, into a `.zip` the portal accepts, without changing its instructions.
4. **Install** every part, in the order `install-steps.md` gives (see [below](#installing-what-build-hands-over)).
5. **Evaluate:** an `evaluation-set.csv` for the **Evaluate** tab. You run it and paste or upload the results; it ties each failure to a part of the plan and proposes a specific change. Build rebuilds the changed parts, you install them, and evaluate runs another round, until the set passes.

To reach a specific skill, ask for what it does: "plan my agent", "build the agent from this plan", "package this skill", "test my agent", or paste evaluation results. Naming the skill outright works too.

### The plan file: `agent-plan.md`

`agent-plan.md` is the only thing the four skills pass between them, and the only memory between chats. Every skill reads it if you attach it, never asks again for what it holds, updates the sections it owns, and hands back the whole file.

The round trip:

1. A skill hands you `agent-plan.md`. **Save it, and keep only the newest copy.**
2. When you start a new chat (after any upload, or when a long interview ends), **attach `agent-plan.md` first**, then type the request the last skill gave you.
3. The skill picks up where the file says: the plan skill at the first unfinished section, build at the parts marked `planned` or `changed`, evaluate at the last round in its log.

Each part the agent installs has a status in the file: `planned`, `handed over` (build gave you its file or steps), `installed` (you told a skill it is in the agent) and `changed` (evaluate changed it after a round). The file's **Status > Next step** line always names what to do next. The format is in [`docs/agent-plan-format.md`](docs/agent-plan-format.md), with a blank copy in [`templates/agent-plan.md`](templates/agent-plan.md).

The file holds connection names and sign-in types, never a password, key or connection string. Facts the skills can't confirm for your tenant are written as "check in your tenant" and listed in section 14 until you confirm them.

### Installing what build hands over

Build's `install-steps.md` gives the exact name and description to type for every part, and a check to run in **Preview** for each. The order matters: nothing is added before a part it refers to, and the instructions go in after every part they name, because they take effect at once, in the open chat too. Only triggers, which start the agent rather than being named by it, come after them.

1. **The agent**, if it doesn't exist yet, on the Microsoft Copilot harness.
2. **Model:** **Build** > **Model**, as the plan names.
3. **Memory** (preview): **Build** > **Memory**, only if the plan names something to remember across conversations.
4. **Knowledge sources:** **Build** > **Knowledge** > **Add knowledge**, one per source the plan names (files, SharePoint, OneDrive, public websites and the other source types), with who can read it. The agent's instructions route to these sources, so an agent installed without them answers from nothing.
5. **Workflows:** build each in the designer from its `build-brief-<name>.md`, publish it, then it appears as a tool.
6. **Tools:** **Build** > **Tools** > **Add a tool**: each connector with only the actions the plan names, each MCP server, and each workflow; Work IQ and computer use as the steps say.
7. **Connected agents:** **Build** > **Add a connected agent**, one per agent the plan hands work to. The agent to connect must exist and be published first, and it can't hand work on to another.
8. **Custom skills:** **Build** > **Skills** > **Add skill** > **Upload a skill**, each `.md` or `.zip` build gave you.
9. **Instructions:** **Build** > **Instructions**: replace the text with the whole of `instructions.md`, then **Save**.
10. **Triggers**, if the plan has any.
11. **Start a new chat**, test each part once as its check says, tell build which parts work so the plan marks them `installed`, then attach `agent-plan.md` and ask `copilot-studio-evaluate` to test the agent.

A part the plan says `none` for is skipped. Steps that rest on a fact nobody has confirmed say "check in your tenant".

### When it passes

Evaluate writes `ready: …` in the plan's Next step when the set passes. Then **delete the four `copilot-studio-*` skills** from the agent (select the **X** next to each in the components panel, then confirm) and publish. They are build tools: no `copilot-studio-*` skill should be installed on an agent you publish, and they take skill slots your agent's own skills need.

### If a skill does not respond as expected

- **Nothing happens:** are you in the conversation you uploaded it from? Installed skills do not reach a running conversation. Start a new chat. If it still does nothing, check it appears in the components panel: a skill that fails validation is skipped silently.
- **The agent says its own `SKILL.md` is empty:** it isn't. A skill installed from a `.zip` is stored as a `<!-- bic:bundle=… -->` pointer, so an agent reading its own file finds a marker and concludes the package is broken. Ignore the diagnosis and start a new chat.
- **The wrong skill answers:** ask for what the skill does, or say its name.
- **It asks for something you already gave it:** you are probably in a new chat without the plan. Attach the newest `agent-plan.md`.

### Upgrading from v0.3.x

v1.0 replaces the six v0.3.x skills (`copilot-studio-agent-creator`, `copilot-agent-review`, `copilot-instructions-creator`, `copilot-find-skills-and-tools`, `copilot-skill-creator`, `copilot-evaluation-creator`). Delete those from your agent before uploading the four. The four don't read an `agent-brief.md` from v0.3.x as a plan. Start with the router, and attach the old brief when `copilot-studio-plan` asks for material: it is still your design record, but the interview asks for what the new plan needs.

## Diagnostics

`script-probe` is not part of the release. It is a throwaway skill for checking how a tenant behaves: whether bundled scripts execute, whether bundled reference files are readable, and which Python packages the sandbox has. Build it from this repository with `pwsh scripts/build-release.ps1 -Diagnostics`, which adds `script-probe.zip` to `dist/`. Upload it when you are investigating something, read what it reports, then delete it.

## Repository

```
skills/       one folder per skill; SKILL.md plus any references
diagnostics/  throwaway probes for checking tenant behaviour; not released
docs/         research notes behind the design decisions, the agent-plan.md format, and release notes
templates/    blank files the skills embed or bundle, such as agent-plan.md
scripts/      builds the release assets and checks the skills
tests/        tests for the scripts, a trigger list per skill (tests/triggers/), and synthetic material for the end-to-end examples (tests/examples/)
```

Releases carry the uploadable assets, built by `scripts/build-release.ps1` from `skills/` only: a bare `.md` for a skill that is a single `SKILL.md`, a `.zip` for one that bundles anything. `-Diagnostics` adds the probes in `diagnostics/`. The repository itself stays source-only, except for the synthetic test files in `tests/examples/`: they are checked in next to the scripts that make them, so a tenant test can upload them without running anything.

The script is where the packaging traps live. It refuses a skill whose frontmatter `name` does not match its folder, writes zip entries with forward slashes — `Compress-Archive` writes backslashes, which the format forbids and Copilot Studio can reject with no useful error — and `-Verify` checks every archive has `SKILL.md` at its root and no file carries a UTF-8 BOM.

`scripts/check_skills.py` runs on every pull request. It checks each skill in `skills/` and `diagnostics/` against [the skill contract](docs/research/copilot-studio-skill-contract.md), because Copilot Studio skips a skill that breaks it with no error: valid YAML frontmatter, a `name` that follows the rules and matches its folder, a single-line `description` of at most 1024 characters, a `SKILL.md` under 500 lines and under 20,000 characters, and no folders inside `references/`. It then runs the release build with `-Verify` and fails unless the build makes exactly one `.md` or `.zip` per skill in `skills/`, and nothing else. Each failure names the file, or the skill whose release asset is wrong. To run it locally you need Python 3 with PyYAML, and `pwsh`:

```
python3 scripts/check_skills.py
python3 -m unittest discover -s tests
```

## Status

The four skills were written against Microsoft Learn as checked on 2026-12-24, and have not yet been run end to end in a tenant. Before release they are checked in a personal or trial tenant: each skill's trigger list in [`tests/triggers/`](tests/triggers) (prompts that must fire it and prompts that must not), and both example agents built with the four skills, from the synthetic material in [`tests/examples/`](tests/examples). The result is recorded on the release.

These platform behaviours were observed in a live tenant on v0.3.x, when the harness was called the GitHub Copilot harness. Each row says how, so you can judge it or repeat it.

| Claim | How it was checked |
|---|---|
| A `.zip` with `SKILL.md` at its root installs | uploaded; a bundle wrapped in a folder is rejected with *"Bundle is missing a root-level SKILL.md file"* |
| A bare `SKILL.md` installs | uploaded; stored inline rather than behind a bundle pointer |
| Bundled `references/` are readable at runtime | the agent quoted a marker string that exists nowhere but inside the bundle |
| Bundled `scripts/` execute | `script-probe` ran its bundled script and returned its output (2026-09-20) |
| An installed skill does not reach a conversation already running | a skill that looked inert became active in a new chat, unchanged |
| Saved Instructions *do* reach a conversation already running | a fingerprint token added mid-conversation appeared in the very next reply |
| An agent holds more than eight skills (checked 2026-10) | nine or more uploaded with no refusal, all listed in the components panel, and one past the eighth activated in a new chat |

**Not checked, and stated here rather than implied:**

- **That each of the four activates on a plain-language request.** A skill activates on its `description`; the trigger lists are how to check it in your tenant.
- **The facts in [#28](https://github.com/matheus-sancha/copilot-studio-skills/issues/28):** the harness's current name, the skill ceiling and size limit, the sandbox today, how long an agent waits for a workflow, the portal's own "Generate with AI" options, and whether **Add skill > From GitHub** exists. The skills write each of these as "check in your tenant".
- **Whether an added tool reaches a conversation already running.** The install order puts tools before the new-chat test, so nothing depends on it.

The sandbox and format facts behind these skills are recorded in [`docs/research/`](docs/research), marked according to whether they came from Microsoft's documentation or from direct observation. Those notes date from v0.3.x and use the harness's old name.

## License

MIT — see [LICENSE](LICENSE).
