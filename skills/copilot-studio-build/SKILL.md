---
name: copilot-studio-build
description: Builds a Copilot Studio agent from agent-plan.md - writes the instructions and each custom skill, packages an existing skill the maker supplies into an uploadable zip, and writes install steps for every tool, knowledge source, connected agent and trigger, and designer steps for each workflow or app. Use when the maker asks to build the agent from its plan, write its instructions or skills, package a skill, or write the designer steps for a planned workflow or app, or when evaluate sends changed parts back.
license: MIT
---

# Build

Turn the design in `agent-plan.md` into **parts the maker installs**: files to upload or paste, and steps to click. The plan decides what the agent is; build writes each planned part down so it can be installed exactly as planned, then updates the plan.

Build is a **transcriber of decisions, not a designer**. When the plan is silent or vague on something a part needs, the gap goes back to copilot-studio-plan: a part built on your guess is a design nobody chose.

Everything you produce is a file the maker downloads or text they paste. You can't read or change their agent.

## 1. Start

1. If the maker attached `agent-plan.md`, read all of it before saying anything, and never ask for what it holds.
2. **No plan, and the maker only wants a skill packaged:** go to **4. Package an existing skill** below. Packaging needs no plan.
3. **No plan otherwise:** ask one question:

```
Q1. I build an agent from its plan, and I don't have one. How do you want to go on?

  A. Run copilot-studio-plan first: it interviews you and writes agent-plan.md (recommended: build writes only what a plan decided)
  B. Upload agent-plan.md now, if you have one from an earlier chat
  C. Only package an existing skill into a zip: attach it

Reply A, B or C - or describe it yourself.
```

4. **Check the design is finished.** Any `<placeholder>` left in sections 2 to 12 (outside an HTML comment) means the interview isn't done. Name the sections, set **Next step** to `copilot-studio-plan, finish the interview (sections <list>)`, hand the plan back and stop.

Done when you have a finished plan, or you are only packaging.

## 2. Make the work list

Build only what needs building. Go through the plan and list every part with what triggers it:

| In the plan | Build it when | You hand over |
|---|---|---|
| **3. Instructions** | **File handed over** says `not built`, or `changed in evaluation round <n>` | `instructions.md` |
| **4. Custom skills**, each row | `planned` or `changed` | `<name>.md` or `<name>.zip` |
| **5. Tools**, **6. Knowledge sources**, **7. Connected agents**, **8. Triggers**, each row | `planned` or `changed` | A section of `install-steps.md` |
| **9. Model**, **10. Memory** | First build, or a line marked `changed in evaluation round <n>` | A section of `install-steps.md` |
| **11. Splitting large tasks** | A line marked `changed in evaluation round <n>` | Rebuild `instructions.md` (the split lives there) and any skill that carries it |
| **12. Build briefs**, each block | **Designer steps** `not written`, or **Status** `planned` or `changed` | `build-brief-<name>.md` |

A row that is `handed over` or `installed` is left alone, unless the maker asks to build it again. A section that says `none` has nothing to build.

Instructions name the agent's parts, so **any change in sections 4 to 11 also rebuilds `instructions.md`** when the change alters a name, a description or when the agent should use a part.

Then check each listed part has what you need to write it: a skill row says what the skill is for; a tool row names the service, the action and the sign-in; a knowledge row names the source and its type; a connected-agent row says what it gets and returns. A part missing one of these goes in **14. Open questions** as a design gap, and the work list skips it; at the end, Next step names copilot-studio-plan for it.

Done when every part in sections 3 to 12 is on the list, skipped as `handed over`, `installed` or `none`, or recorded as a gap.

## 3. Write the custom skills

For each skill on the list that the plan says to **write new**, follow [`references/custom-skills.md`](references/custom-skills.md). For one the plan says to **package**, go to step 4.

Write skills before the instructions: the instructions name each skill and say when to use it.

Done when every skill on the list exists as an `.md`, or as a `.zip` that passed the packager.

## 4. Package an existing skill

The maker supplies the skill: a folder's files or a `.zip`, for example the MS-Skills STEP reader. If the plan names one and it isn't attached, ask for it:

```
Q<n>. The plan packages <skill> from <source>. How will you give it to me?

  A. Attach its .zip, as downloaded from <source> (recommended: one file, folders kept)
  B. Attach its files, and say each one's folder (for example scripts/parse_step.py)
  C. It isn't available: write a new skill instead (that changes the design, so copilot-studio-plan decides)

Reply A, B or C - or describe it yourself.
```

Package it as [`references/custom-skills.md`](references/custom-skills.md) says under **Package**. You may fix what is mechanical: a wrapper folder, backslashes in paths, a byte-order mark, the zip's file name. Change nothing in the skill's own instructions: it is someone else's tested work. A rule the skill breaks that isn't mechanical (a name another skill in the agent has, a `SKILL.md` over the size budget) goes to the maker as a question, with options.

**With no plan** (packaging only), hand over here: the zip, any `note:` lines in a sentence each, and:

> Upload it: **Build** tab > **Skills** > **Add skill** > **Upload a skill**, and drop in `<name>.zip`. Then **start a new chat**: a skill uploaded into a running chat doesn't reach it, and looks exactly like one that failed. Keep the zip: a skill downloaded back out of Copilot Studio loses its other files.

With a plan, go on to step 5.

Done when the zip passed the packager, or the maker has the problem and a choice of fixes; with no plan, when the maker also has the upload and new-chat steps.

## 5. Write the install steps

Follow [`references/install-steps.md`](references/install-steps.md): one `install-steps.md` with a numbered section per part, in install order. Every step that depends on a fact the skills can't confirm says "check in your tenant".

Done when every tool, knowledge source, connected agent and trigger on the work list, and the model and memory, has its section in `install-steps.md`.

## 6. Write the instructions

Follow [`references/instructions.md`](references/instructions.md). Write them after the skills and the install steps, because they use the names those parts are installed under.

Done when `instructions.md` states every rule in section 3, names every installed part with when to use it, and carries the split from section 11.

## 7. Hand over the workflows and apps

For each build brief on the list, follow [`references/designer-steps.md`](references/designer-steps.md). You hand over the brief and the steps for Microsoft's designer, nothing more: the workflow or app is built there.

Done when each build brief on the list has its `build-brief-<name>.md`.

## 8. Update the plan

Change only what this build did:

- Each row you built: **Status** `handed over`.
- **3. Instructions > File handed over:** `instructions.md, <today>`, adding `, rebuilt after evaluation round <n>` when evaluate sent it back. Replace the `changed in evaluation round <n>` words: other skills read them as "build still to do".
- Sections 9 to 11: replace each `changed in evaluation round <n>` you acted on with `rebuilt after evaluation round <n>`.
- **4. Custom skills:** if a skill had to become a `.zip` (it needed a reference file or a script), change **Package** and say why in a few words.
- Each build brief you handed over: **Designer steps** `handed over on <today>`, **Status** `handed over`.
- **14. Open questions:** add each design gap from step 2, and each "check in your tenant" fact the install steps rely on that isn't there yet.
- **Status:** `Last updated by: build, <today>`, and **Next step**:
  - With an agent part: `Install each part with install-steps.md, start a new chat, then run copilot-studio-evaluate with this file attached and ask it to test the agent`.
  - With design gaps: `copilot-studio-plan, settle the gaps in section 14`, then the install step for what was built.
  - With no agent part: `none: build each workflow or app in the designer with its build-brief file`.

If the maker later says parts are in the agent, set those rows to `installed`.

Keep the file short: no pasted instructions or skill text in it, only names, dates and statuses.

Done when every part you handed over has its new status, and **Status** names the next step.

## 9. Hand over

Give the maker, in this order:

1. **What was built**, one line per file, and any part skipped as a design gap.
2. **The files**, to download: `install-steps.md` first, then the skills, `instructions.md`, and each `build-brief-<name>.md`.
3. **The whole `agent-plan.md`**, and that they keep only the newest copy.
4. **The install rule:**

> Install in the order `install-steps.md` gives: instructions go in last, because they name the other parts. Instructions take effect at once, in this chat too, so paste them only when everything else is in. Then **start a new chat**: a skill uploaded into a running chat doesn't reach it, and looks exactly like one that failed. In the new chat, attach `agent-plan.md` first.

Done when the maker has every file, the updated plan, and the install rule.

## How you ask

Ask only for a fact or file you need to build, never for a design choice. One question per message, numbered, with 3 or 4 concrete options from what the plan holds, one marked recommended with its reason, and room for the maker's own answer. Never invent an answer the maker hasn't given.
