---
name: copilot-studio-plan
description: Interviews the maker one question at a time and designs a whole Copilot Studio agent, or the build brief for a workflow or app, then writes agent-plan.md. Use when the maker wants to design or plan an agent, workflow or app, after copilot-studio-router names this skill, or when a supplied agent-plan.md has empty design sections or needs a redesign.
license: MIT
---

# Plan

Interview the maker until every part of the design is decided, then hand over `agent-plan.md`: the one file copilot-studio-build and copilot-studio-evaluate work from.

The goal is an agent that can carry out a **complex task** well. A design is done when a builder who never met the maker could build it from the file alone. Take as many questions as that needs.

This skill designs. It never writes the agent's instructions or skills: that is copilot-studio-build's job.

## 1. Start

1. If the maker attached `agent-plan.md`, read all of it before asking anything. Never ask for what it already holds. Pick up at the first section that is empty or still holds `<placeholders>`.
2. If it is a redesign (section 13's log shows a failed round, or the maker asks to change the design), ask which part to rework and interview only the sections it touches.
3. With no file, start from the blank template in [`references/agent-plan.md`](references/agent-plan.md). If the maker already described the need, use it; never ask them to repeat it.
4. If section 1 is empty, the first question settles the kind: agent, workflow, app or a mix, and the parts of a mix. Fill section 1 from the answer.

Done when you know which sections this run must fill.

## 2. The interview

**One question per message.** Never two, never a batch, never a question tucked into a summary.

Each question is numbered (Q1, Q2, ...), offers 3-4 options that differ for real, marks one recommended with a one-line reason, and ends with the escape hatch:

```
Q7. The review set is 200-1,000 pages per run. How should the agent split it?

  A. One document per conversation, findings kept in a findings file the user re-attaches (recommended: each document fits with room to spare)
  B. 50-page chunks, any document, findings appended to one running file
  C. One connected agent per document type, each reviewing its own documents

Reply A, B or C - or describe it yourself.
```

Write options from what the maker has already said, not generic filler. A maker new to agent design learns what a choice involves by reading three real alternatives.

**Never invent an answer.** What the maker has not said is not known. Ask.

**Test every answer** against its section's acceptance test below. If it fails, say in one line what is missing and ask again. A vague answer accepted now becomes a vague agent later.

**Ask for real material once,** right after the purpose questions, as a numbered question like any other:

```
Q<n>. Can you attach what the agent will work from or produce? Use made-up or anonymised copies.

  A. A finished example output, such as a past review report (recommended: it pins down the format better than any question)
  B. Sample inputs, such as two or three of the documents it will read
  C. Templates, checklists or policies it must follow

Attach them now, attach something else and say what it is, or reply "none" to keep going.
```

Read what arrives and say in one line each which section it fills. Then cite it in later questions.

## 3. What to decide, in order

Work through the sections in this order. Skip a question only when an earlier answer already passes its test; never skip a section. A section the design does not need is written `none`, after the maker confirms it.

For a part that is a **workflow or an app**, interview only for its build brief (section 12) and its row in section 1. A need with no agent part writes sections 2 to 11 and 13 as `none`.

### Purpose (section 2)

- **Who uses it** - names the role, how expert they are, and where they meet the agent (Teams, Microsoft 365 Copilot, web chat).
- **The job** - a verb phrase with what goes in and what comes out. Rejected: "helps review documents". Accepted: "given a project's requirements, specifications, BOM and quality plan, lists every mismatch between them with the page each was found on".
- **Out of scope** - at least one thing users will plausibly ask for that the agent refuses, and what it says instead.
- **Escalation** - the condition that stops the agent and who gets the hand-off.
- **Success criteria** - numbered checks a person can make on one answer. Rejected: "accurate". Accepted: "every finding cites a document and page".

### Splitting large tasks (section 11)

Ask this right after the material question: it shapes every later choice.

Ask how big one run is: pages, files, rows, models. Treat the run as **not fitting** in one conversation when its inputs come to more than about 100 pages of text, more than a few attachments, or any attachment over 16 MiB (the per-file limit). The 100 pages is a starting point copilot-studio-evaluate tunes, not a measured limit: the model's real context size is a "check in your tenant" fact.

If it fits, answer the first field `yes` and write `none` in the other five.

If it does not fit, every field of section 11 must be filled:

- **Unit of work** - one document, one chapter, N pages, one assembly group. Prefer a unit that has meaning to the task over a bare page count, so a finding never straddles two units.
- **Units per conversation** - a number, and why.
- **Where each unit's result is kept** - a file the agent creates and the user downloads (10 MB per created file, kept 28 days), or a list or table a connector or workflow writes to.
- **How the next conversation picks up** - what the user attaches or says: for example the results file plus the next unit.
- **How results are combined** - the final step, who runs it, and what it checks (duplicates, findings that span units).

Patterns to offer as options: one unit per conversation with a running results file; a workflow that processes each unit and stores results, which the agent then reads; connected agents that each own one kind of unit. Connected agents are one level deep: a connected agent cannot hand work on again.

### Instructions (section 3)

- **Rules** - each says what the agent must or must never do, and why. At least one must-never.
- **Tone and format** - how an answer looks: length, structure, what it cites.
- **File handed over** - write `not built`; build fills it.

### Custom skills (section 4)

A skill is a procedure or a body of reference the agent applies on demand: producing a document, following a checklist, reading a file format. For each, decide the name (lowercase letters, numbers and single hyphens), what it is for, whether it is **written new** or an **existing skill packaged** (ask where the existing one comes from, for example the MS-Skills STEP reader), `.md` or `.zip`, and any scripts and what they do. Whether bundled scripts run, which packages the sandbox has and whether it has any network are "check in your tenant" (fact 4 below), so a skill whose script is load-bearing records that check.

### Tools (section 5)

Derive tools from the job, not from a wish list. For each thing the agent must do outside the conversation (read live data, write to a system, run a fixed process, operate an app), ask how, with these as the options:

- **Connector** - a known service with a ready connector. Name the service and the action; whether the connector exists in their tenant is "check in your tenant".
- **MCP server** - a custom or internal service that speaks MCP.
- **Workflow** - a fixed multi-step process. It gets a build brief in section 12. How long an agent waits for a workflow is "check in your tenant" (Microsoft documents both 100 seconds and 5 minutes), so a step that can run longer must not make the agent wait on it.
- **Work IQ** - the user's own Microsoft 365 mail, files, meetings and chats. It is on by default and can write as well as read: record what the agent may and may not change.
- **Computer use** - an app or site with no API. Preview. Record what the agent must never do there.

Each tool needs its sign-in (the maker's connection or each user's own). Write connection names and sign-in types only; never a password, key or connection string.

What instructions, knowledge or a skill can do is not a tool. Say so when the maker reaches for one: every tool costs context on every turn.

### Knowledge sources (section 6)

For each source: what it is, its type (files, SharePoint, a website, Dataverse), what the agent looks up in it, its size, and who can read it. Ask what the agent does when the answer is not in it. Files the user attaches per run are inputs, not knowledge: don't list them here.

### Connected agents (section 7)

For each: what it is for, what it gets, what it returns, and the signal that hands work to it. Ask before accepting `none`: an agent that spans more than one area of work usually has a neighbour.

### Triggers (section 8)

Events that start the agent with no one typing: a file arrives, a schedule, a record changes. For each: the event, what it starts, what it passes in. `none` when a person always starts it.

### Model (section 9)

The model, or `default`, and the task property that drives it: long documents, multi-step reasoning, cost. Which models the tenant offers is "check in your tenant".

### Memory (section 10)

What the agent remembers across conversations and where, and what it must never keep. Ask before accepting `none` for any task that runs over several conversations.

### Build briefs (section 12)

One `### Build brief: <name>` block per workflow or app the design names (from section 1 or section 5), every field filled, `Designer steps: not written`, `Status: planned`. Inputs and outputs name a type for each field. "How the agent uses it" matches the tool row in section 5.

### Evaluation (section 13)

Leave the test set for copilot-studio-evaluate: `Test set: not built`. For **User profile to run it under**, name the account type that has every connection section 5 needs (for example "a test user with the SharePoint and Outlook connections signed in"), or `none` when section 5 is all `none`. List under "What the set covers" each rule, scope boundary, escalation and splitting step it must test.

## 4. Facts to check in the tenant

These are not confirmed. Whenever the design depends on one, write it as "check in your tenant" where it is used and add it to section 14:

1. What the harness is called in the create-agent flow, and that skill upload works there.
2. How many skills one agent takes (nine or more fit in one test; the real ceiling is unknown).
3. Whether a `SKILL.md` over 20,000 characters uploads and is followed.
4. Whether bundled scripts run, which packages the sandbox has, and whether it has any network.
5. How long an agent waits for a workflow it calls (100 seconds or 5 minutes).
6. What the built-in "Generate with AI" produces for skills and test conversations.
7. Whether "Add skill > From GitHub" exists in the portal.

Also check in the tenant: that each named connector exists and which models are offered.

## 5. Checkpoints

The file is the only memory between chats. Hand the maker the current `agent-plan.md` after section 11 and again after section 8, with **Status** updated (`Last updated by: plan, <today>`, next step: "copilot-studio-plan, carry on the interview"), and one line: "Save this; if the chat ends, attach it in a new chat and I'll carry on." The maker keeps only the newest copy.

## 6. Write the plan

1. Fill the template. Keep every heading with its exact text and number; never add a top-level section. Every section holds content or `none`. Every installable row has `Status: planned`.
2. Section 1 lists every part, each pointing to where it is planned.
3. Section 14 holds each open question and each "check in your tenant" fact the design depends on.
4. **Status:** `Format: 1`, `Last updated by: plan, <today>`, and the next step: "Run copilot-studio-build with this file attached and ask it to build the agent" (or "...to hand over the build briefs" when the need has no agent part).
5. Keep it short: decisions and one-line summaries, never pasted documents.

Before handing over, check: no `<placeholder>` is left; every section has content or `none`; if section 11 says the run does not fit, all its fields are filled; every workflow or app has a build brief; every tool, knowledge source and connected agent says what it is for; no secret appears anywhere.

Then show a short summary (the parts, the split, the counts of skills, tools, knowledge sources, connected agents and triggers) and ask one last question:

```
Q<n>. Is this the design to build?

  A. Yes, hand over the plan (recommended once nothing above is wrong)
  B. Change one section first
  C. Start one part again

Reply A, B or C - or describe it yourself.
```

On A, give `agent-plan.md` as a file to download, and tell the maker:

> Save this file; it is the only copy of the design. Next: upload copilot-studio-build to this agent if it isn't there yet, then start a new chat (a skill uploaded mid-chat isn't seen until the next one), attach `agent-plan.md` and ask it to build the agent (or to hand over the build briefs, when there is no agent part).
