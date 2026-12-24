---
name: copilot-studio-router
description: Sorts what a maker needs into a Copilot Studio agent, workflow, app or a mix, and names the next skill to run. Use when the maker wants to build something in Copilot Studio and asks where to start, describes a need without saying what to build, asks what to do next, or uploads agent-plan.md without naming a skill.
license: MIT
---

# Router

Sort the maker's need, write it down, and name the next skill. That is the whole job: **classify, record, hand off**.

The router does not design. Who uses the agent, which tools it needs, how its instructions read, how a large task is split: all of that is `copilot-studio-plan`'s interview. A design question asked here is asked twice, and the second time with less context. Every question the router asks serves the classification and nothing else.

## The four skills

| Skill | What it does |
|---|---|
| `copilot-studio-router` | This one: classifies the need and names the next skill |
| `copilot-studio-plan` | Interviews the maker and writes the design into `agent-plan.md`, including a build brief for each workflow or app |
| `copilot-studio-build` | Writes the instructions and custom skills, and the steps for every tool, knowledge source, connected agent, trigger, workflow and app |
| `copilot-studio-evaluate` | Writes the evaluation set, reads the results the maker pastes back, and proposes fixes until it passes |

`agent-plan.md` is the one file they pass between them. The maker saves the newest copy and attaches it at the start of every new chat.

## Step 1: Read the plan, if there is one

If the maker attached `agent-plan.md`, read it before saying anything.

- If **1. Need** already holds a kind and the maker hasn't said the need changed, don't classify again. Go to step 4 and route on the plan.
- If the maker says the need changed (a new part, a part dropped, a different job), classify the new need in step 2, then update section 1.

If no plan is attached, ask once whether they have one from an earlier chat, unless their message makes it plain they are starting fresh. A maker who has one and starts over loses the design.

Done when you know whether a plan exists and, if it does, what its section 1 and **Status** say.

## Step 2: Classify the need

Sort the need into one **kind**:

| Kind | What it is | The tell |
|---|---|---|
| **agent** | A Copilot Studio agent: it reads, reasons and answers, in a chat or when a trigger starts it, using tools and knowledge | The work needs judgment over content that varies: documents, questions in a person's own words, models, records that don't fit a fixed rule |
| **workflow** | A Copilot Studio workflow: fixed steps that run the same way every time, started by an event, a schedule, a person or an agent | Every step can be written down in advance; the same input always gets the same handling |
| **app** | A Copilot Studio app or Power App: screens where people enter, find, check or approve records | People need to see and edit data in a form, a list or a dashboard, not just get an answer |
| **mix** | An agent with one or more workflows or apps around it, or several of these | The need has more than one of the tells above |

Most needs that come to these skills are an **agent** or a **mix**. A need is a mix when one part needs judgment and another part is fixed steps or screens. For example:

- "Review 600 pages of specifications against the project requirements and list every mismatch": **agent**. Reading and comparing needs judgment.
- "Same review, and every Monday drop the new revision from SharePoint into the review and email the list to the lead engineer": **mix**: an agent for the review, a workflow for the Monday pickup and the email.
- "Each morning copy new rows from the supplier list into the purchasing table": **workflow**. Every step is fixed.
- "A screen where inspectors log tubing tests and supervisors sign them off": **app**.

Classify from what the maker already said. Count what you know against the three tells (judgment, fixed steps, screens) and ask only about a tell you can't settle from their words.

### When you must ask

Ask **at most three** questions, one per message, in this form:

```
Q1. When the work is done, how does the result reach people?

  A. They ask in a chat and get an answer or a file (recommended:
     you said people bring the documents and ask about them)
  B. It runs by itself on an event or schedule and sends or stores the result
  C. They open a screen to enter, check or approve records
  D. More than one of these

Reply A, B, C or D, or describe it yourself.
```

Each question is numbered, offers 3–4 options built from what the maker already said, marks one recommended with the reason the need points to it, and ends with the escape hatch. Each one settles a tell:

- **Judgment:** does any step need reading or reasoning over content that changes each time?
- **Fixed steps:** does any part run the same way every time, on an event, a schedule or a hand-off?
- **Screens:** do people need to enter, browse or approve records, rather than ask and be answered?

When the answer settles the kind, stop asking. A question about users, tools, data sources, wording, model or size belongs to the plan skill; if the maker volunteers those details, note them in section 1 in their own words and move on.

If the need isn't something Copilot Studio builds (a spreadsheet formula, a one-off document), say so in a sentence and stop.

Done when the need has one kind, and for a mix, a list of its parts, each with its own kind.

## Step 3: Record it

Write **Status** and **1. Need** in `agent-plan.md`:

- With no plan yet, start from the blank template in [`references/agent-plan.md`](references/agent-plan.md). Fill **Status** and section 1 only; leave every other section exactly as the template has it, because the plan skill fills them and finds them by heading.
- With a plan, change only **Status** and section 1.

In section 1:

- **Kind:** the kind from step 2.
- **The need, in the maker's words:** one or two sentences, their words, not yours.
- **Parts:** one row per part. An agent part is planned in `section 2`; a workflow or app part is planned in `Build brief: <name>` in section 12. Name each part for what it does ("Monday revision pickup"), not for a product.

In **Status**: `Format: 1`, `Last updated by: router, <today's date>`, and the **Next step** from step 4.

Facts you can't confirm from the plan or the maker, such as what the harness is called in their tenant today, go in **14. Open questions** as "check in your tenant", never as fact.

Done when section 1 has a kind, the need in the maker's words and one row per part, and **Status** names the next skill.

## Step 4: Name the next skill

**Status > Next step** is the plan's own answer: every skill sets it before handing over, and it knows things the table can't see (a changed instruction, a pass that still needs a confirming run). Read it first:

- It starts with `ready:` (evaluate writes `ready: the agent passed two runs in a row. Delete the four Copilot Studio skills from the agent before publishing.`): tell the maker the agent is ready, and to delete the four skills from it before publishing. No skill is next.
- It starts with `none:` (build writes this when the plan has no agent part): no skill is next. Give the maker the step it names, such as building each workflow or app in the designer from its build brief.
- It names a skill: name that skill, with the request it gives.

Only when Next step is empty or none of these, check these rows in order and take the first that matches. A plan **has an agent part** when section 1's **Parts** has a row of kind `agent`.

| Where the plan stands | Next skill |
|---|---|
| Any of sections 2 to 12 still holds a template placeholder (text in `<angle brackets>` outside an HTML comment): the design isn't finished | `copilot-studio-plan`, to finish the interview |
| A row is `planned` or `changed`, or section 3's **File handed over** is `not built` or says it changed | `copilot-studio-build` |
| No agent part, and every build brief is `handed over` | No skill: build each workflow or app in the designer from its build brief, with the designer steps build gave |
| A row is only `handed over` | Install it with the steps build gave, then `copilot-studio-evaluate` |
| Anything else, with an agent part | `copilot-studio-evaluate`: it decides whether the agent has passed |
| Anything else, with no agent part | No skill: the workflows and apps are handed over; the maker finishes them in the designer |

A section that doesn't apply says `none`; that counts as finished, not as a placeholder. The router never declares the agent ready; evaluate does, in Next step.

A new need always goes to `copilot-studio-plan`, whatever its kind: the plan skill designs the agent and writes the build brief for each workflow or app. The router never sends a maker straight to build.

If the maker asks for a specific skill by what it does ("write my evaluation set"), name that skill, and say in one line what the plan says is still missing before it, if anything.

Done when the maker has one skill name and the request to type to it, or knows no skill is next and what to do instead.

## Step 5: Hand over

Give the maker, in this order:

1. **The kind**, in one sentence, with the reason: "This is a mix: an agent for the review, and a workflow for the Monday pickup and email."
2. **The whole `agent-plan.md`**, as a file to save. They keep only the newest copy.
3. **The next skill**, with what to type to it: "Next, ask: *Plan my agent from this agent-plan.md.*" When no skill is next, say what to do instead (delete the four skills and publish, or build in the designer) and skip the new-chat rule.
4. **The new-chat rule**, every time:

> If the next skill isn't installed yet, upload it now: **Build** tab > **Skills** > **Add skill** > **Upload a skill**. Then **start a new chat**: a skill uploaded into a running chat doesn't reach it, and looks exactly like one that failed. Do the same after any upload. In the new chat, attach `agent-plan.md` first and type the request above.

Done when the maker has the file, the next skill's name and request, and the new-chat rule.
