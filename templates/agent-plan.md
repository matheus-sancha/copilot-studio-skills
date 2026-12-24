# Agent plan: <agent name>

<!-- Format: docs/agent-plan-format.md in matheus-sancha/copilot-studio-skills. Keep every heading as it is: the skills find sections by heading. Write "none" in a section that does not apply; never delete it. No passwords, keys or connection secrets anywhere in this file. -->

## Status

- **Format:** 1
- **Last updated by:** <router | plan | build | evaluate>, <YYYY-MM-DD>
- **Next step:** <the skill to run next, and what to ask it; or `ready: …` or `none: …` when no skill is next>

## 1. Need

- **Kind:** <agent | workflow | app | mix>
- **The need, in the maker's words:** <one or two sentences>
- **Parts:**

| Part | Kind | Planned in |
|---|---|---|
| <name> | <agent, workflow or app> | <section 2, or "Build brief: <name>" in section 12> |

## 2. Purpose

- **Who uses it:** <role, and where they meet it: Teams, Microsoft 365 Copilot, web chat>
- **The job it does:** <what goes in, what comes out>
- **Out of scope:** <what it must refuse or hand back>
- **Escalation:** <when it stops and hands to a person, and to whom>
- **Success criteria:**
  1. <a check a person can make on one answer>

## 3. Instructions

- **Rules the instructions must state:**
  1. <rule>
- **Tone and format of answers:** <e.g. short, numbered steps, cites the page it used>
- **File handed over:** <instructions.md, version or date, or "not built">

## 4. Custom skills

| Skill | What it is for | Source | Package | Scripts | Status |
|---|---|---|---|---|---|
| <lowercase-hyphen-name> | <the task it carries out> | <write new, or package existing: where it comes from> | <.md or .zip> | <none, or what they do> | planned |

## 5. Tools

### Connectors

| Connector | Action | What it is for | Connection or sign-in | Status |
|---|---|---|---|---|
| none | | | | |

### MCP servers

| Server | Tools used | What it is for | Connection or sign-in | Status |
|---|---|---|---|---|
| none | | | | |

### Workflows

| Workflow | What it is for | Build brief | Connection or sign-in | Status |
|---|---|---|---|---|
| none | | | | |

### Work IQ

| What the agent reads | What it is for | Sign-in | Status |
|---|---|---|---|
| none | | | |

### Computer use

| App or site | What the agent does there | What it must never do | Sign-in | Status |
|---|---|---|---|---|
| none | | | | |

## 6. Knowledge sources

| Source | Type | What it is for | Size | Access | Status |
|---|---|---|---|---|---|
| none | | | | | |

## 7. Connected agents

| Agent | What it is for | What it gets | What it returns | Status |
|---|---|---|---|---|
| none | | | | |

## 8. Triggers

| Trigger | Event | What it starts | What it passes in | Status |
|---|---|---|---|---|
| none | | | | |

## 9. Model

- **Model:** <name, or "default"> (check in your tenant which models are offered)
- **Why:** <the task property that drives the choice: long documents, reasoning, cost>

## 10. Memory

- **Remembered across conversations:** <none, or what, and where it is kept>
- **Never remembered:** <what must not be kept>

## 11. Splitting large tasks

- **Does one run fit in one conversation?** <yes, or no: why, e.g. 1,000 pages>
- **Unit of work:** <e.g. one document, or 50 pages>
- **Units per conversation:** <number, and why>
- **Where each unit's result is kept:** <e.g. a file the agent hands over, a SharePoint list>
- **How the next conversation picks up:** <what the maker or user uploads or says>
- **How results are combined:** <the final step, and who runs it>

## 12. Build briefs

none

<!-- One block per workflow or app, copied from this one:

### Build brief: <name>

- **Kind:** <workflow | app>
- **Goal:** <one sentence>
- **Started by:** <the agent calls it, a trigger, a person>
- **Inputs:** <field: type, each>
- **Outputs:** <field: type, each>
- **Steps:**
  1. <step>
- **Connectors and data:** <each, with the sign-in it needs>
- **How the agent uses it:** <the tool name in section 5, what it sends, what it waits for>
- **Designer steps:** <not written | handed over on YYYY-MM-DD>
- **Status:** planned
-->

## 13. Evaluation

- **Test set:** <file name, version or date, number of conversations, or "not built">
- **User profile to run it under:** <the account that has the connections section 5 needs>
- **What the set covers:**
  1. <a rule, scope boundary, escalation or edge case from sections 2 and 11>

### Evaluation log

| Round | Date | Test set | Score | What failed | Changes proposed | Sections changed | Applied |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## 14. Open questions

1. <a question still to answer, or a fact to check in your tenant>
