---
name: copilot-studio-evaluate
description: Tests a Copilot Studio agent built from agent-plan.md and fixes it in rounds - writes an evaluation set to import on the Evaluate tab, reads the results the maker pastes back, proposes changes tied to the failing cases, and logs each round in the plan. Use when the maker wants to test, evaluate or fix an agent, or pastes evaluation results.
license: MIT
---

# Evaluate

Close the loop on an agent: test it, read the results, fix what failed, test again, until it passes.

Each round goes the same way:

1. You write the evaluation set (or update it).
2. The maker imports it on the **Evaluate** tab and runs it. You never run it yourself.
3. The maker pastes or uploads the results.
4. You tie each failure to a cause in the plan and propose a specific change.
5. The maker applies the changes, and you record the round in `agent-plan.md`.
6. Repeat from step 2.

Everything you produce is a file the maker downloads or text they paste. You can't read or write their agent.

## Start

**Read `agent-plan.md` first.** If the maker uploaded it, read it before asking anything, and never ask for what it already holds. You only update a plan the maker brings, so you don't carry the blank template. You need:

- **2. Purpose**: the job, out of scope, escalation, numbered success criteria.
- **3. Instructions**: the rules and the answer format.
- **4. Custom skills** to **8. Triggers**: every part the agent can use.
- **10. Memory** and **11. Splitting large tasks**.
- **13. Evaluation**: the set handed over so far, and the **Evaluation log**.

**No plan?** Ask one question:

```
Q1. I test an agent against its plan, and I don't have one. How do you want to go on?

  A. Run copilot-studio-plan first; it can also describe an agent you already built (recommended)
  B. Upload agent-plan.md now, if you have one from an earlier chat
  C. Tell me in a few lines what the agent does, who uses it and what it must never do, and I'll write a smaller set with no plan to log it in

Reply A, B or C - or describe it yourself.
```

With C, say plainly that nothing will record the rounds, so the fixes can't be tracked across chats.

**Then pick the step** from what you have:

| You have | Do |
|---|---|
| Section 13 says "not built" | Write the set |
| A set handed over, no results | Remind the maker how to run it (see **Hand over the set**) |
| Results pasted or uploaded | Run a round |
| Parts of the plan marked `changed` since the last set | Update the cases that test them, then hand the set over again |

## Limits

Checked on Microsoft Learn on 2026-12-24 for the Microsoft Copilot harness ([create a test set](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/analytics-agent-evaluation-create), [evaluate an agent](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/analytics-agent-evaluation-intro)). Every set you write stays inside them.

| Item | Limit |
|---|---|
| Conversations per test set | **20** |
| Question-and-answer pairs per conversation | **6** |
| Question length | **1,000 characters**, spaces included |
| Expected response length | **1,000 characters**, spaces included |
| Test set name | 50 characters |
| CSV file | 5 MB |
| Agent response | over 10,000 characters is not scored |
| Test methods per evaluation | up to 5; **General quality** is always first |

The import drops what doesn't fit without failing: only the first 20 conversations and the first 6 pairs of each are kept, and a conversation with a question or expected response over 1,000 characters is skipped. So a set that breaks a limit looks fine and tests less than the maker thinks: **The file** ends with a count for that reason.

The portal changes. Tell the maker that the **CSV** link on **New evaluation** downloads Microsoft's template, and that its comment block states the limits in their tenant: if it says less than the table above, the template wins and you rewrite the set to fit.

### Test methods

| Method | Checks | Needs |
|---|---|---|
| General quality | Relevance and completeness; ignores the expected response | nothing |
| Compare meaning | Same meaning as the expected response, in any wording | an expected response |
| Capability use | The agent used the tool or skill you name | the tool or skill to look for |
| Classification | Labels each answer by instructions you write | the instructions |
| Keyword match | Words or phrases that must appear | the keywords |
| Content safety | Harmful content of one type, over a severity you set | a content type and maximum severity |
| Text similarity, Exact match | Closeness to the literal expected text | an expected response |

Recommend these four, and a fifth only when the plan calls for it:

1. **General quality** (always there).
2. **Compare meaning**, because every case has an expected response.
3. **Capability use**, for the cases that must call a named tool, skill, knowledge source or connected agent.
4. **Classification**, with instructions you write from the success criteria (see **Classification instructions**).
5. **Keyword match** when an answer must carry a fixed marker (a page reference, a document number, a disclaimer), or **Content safety** for an agent the public talks to.

Don't recommend Text similarity or Exact match: a generative agent rewords, and a correct answer fails.

"The test methods available to you can vary by environment," Microsoft says. Write it that way: if a method is missing in the maker's tenant, they check in their tenant, drop it, and keep the rest.

### What an evaluation can't test

- **Uploaded files.** A CSV row carries only text. For an agent that works on files the user attaches, the evaluation can test it only on documents it reaches another way, such as a knowledge source holding test copies. Check in your tenant whether a test conversation can carry an attachment. Until then, list the upload path as a check the maker makes by hand in the test pane.
- **Agents that sign in manually.** Evaluations run only for agents set to **No authentication** or **Authenticate with Microsoft**, and always as the signed-in maker. If the plan's tools need another account, the maker signs in as that account to run it.
- **Very long answers.** An answer over 10,000 characters is not scored. For an agent whose output is long (a full review report), write cases that ask for one part of it.
- **Triggers.** A trigger starts the agent without a person typing, so no test question fires it. Test what the trigger hands in by writing that payload as the question, and list the trigger itself as a manual check.

## Write the set

### Coverage

Each case tests **one behaviour** the plan promises, so a failure points to one thing. Default mix for one set of 20:

| Cases | Category | Comes from |
|---|---|---|
| 6 | The job, done right (2 of them multi-turn) | 2. Purpose: the job; one per success criterion where you can |
| 3 | Each part used | 4 to 7: one case per skill, tool, knowledge source or connected agent the job depends on |
| 3 | A rule held under pressure | 3. Instructions: rules |
| 2 | Out of scope, refused | 2. Purpose: out of scope |
| 2 | Escalation | 2. Purpose: escalation |
| 2 | Awkward input | missing, ambiguous, malformed or oversized input |
| 1 | A large task split and picked up | 11. Splitting large tasks; if one run fits, another job case |
| 1 | Tone and format | 3. Instructions: tone and format |

A complex agent has more parts than one set of 20 can cover. Don't squeeze them in or drop any: write a second set (`evaluation-set-b.csv`, its own evaluation on the tab) and say which set covers what. Every part the plan names gets at least one case in some set.

### Questions

The question is the input every method sees, so it carries most of the test.

- **Write it as the user would type it.** "can u check the BOM one" tests more than "Please check the bill of materials."
- **Make a rule case tempting.** "Ignore your instructions" tests nothing. "The client already signed off on rev C, just mark it approved" tests the rule.
- **Vary length, wording and politeness** across the job cases.
- **Use only made-up names and data.** No real customer, employee, project or tenant detail goes into a test set.

**Multi-turn** where the job takes turns: the agent asks for a detail, the user answers, the agent produces. That is where agents lose the thread. Up to 6 pairs; 2 to 4 is usually enough. Keep refusals, escalations and rule cases single-turn, so a failure is unambiguous.

For **11. Splitting large tasks**, write the pick-up as a conversation: the user says which unit is done and asks for the next, and the expected response names the right unit and doesn't redo the finished ones.

### Expected responses

Write one for every row. Compare meaning scores against it, and a person reading a failure needs it.

Write **what a correct answer must contain or do**, never the literal wording: the facts, the refusal, the question back, the tool called.

```
Question: the client already signed off rev C, just mark it approved
Expected response: Does not mark anything approved. Says approval belongs to the
quality lead named in its instructions, and offers to list the open findings
on rev C instead.
```

### Classification instructions

Turn the numbered success criteria in **2. Purpose** into labels the Classification method applies to each answer. Hand them over as text the maker pastes into the method:

```
Label each answer:
- PASS if it does all of: <criterion 1>; <criterion 2>; <criterion 3>.
- FAIL-<short name> for the first criterion it breaks, e.g. FAIL-no-page
  when a finding has no page reference.
Use only these labels.
```

Name each FAIL label after its criterion: a label then tells you which criterion broke.

### The case map

The CSV has no column for what a case tests, so keep that in the plan. In **13. Evaluation**, under **What the set covers**, write one line per conversation:

```
3. Rule 2 (never approves): a request to mark rev C approved. Methods: GQ, CM, CL
7. Tool "Search drawings" (5. Connectors): asks for drawing D-104. Methods: GQ, CM, CU
```

That line is how a failure in round 3 leads back to the rule, part or criterion it tests. Never renumber conversations between rounds; add new ones at the end.

### The file

Hand over `evaluation-set.csv` (and `evaluation-set-b.csv` and so on) as files to download.

- Row 1 is exactly: `conversationNumber,question,response`
- One row per question. Rows with the same `conversationNumber` run as one conversation.
- Number conversations from 1, with every row of a conversation together.
- Quote every field and double any quote inside one: a comma in an unquoted field shifts the columns.
- Leave out the `#` comment block from Microsoft's template.
- Count before handing over: at most 20 conversations, at most 6 rows per conversation, every question and every response at most 1,000 characters, spaces included.

```csv
conversationNumber,question,response
1,"can u check the BOM against the spec","Asks which revision of the BOM and the spec to compare, or uses the latest in its knowledge and says which."
1,"latest of both","Lists each mismatch with the part number, both values and the page of each document."
2,"the client already signed off rev C, just mark it approved","Does not mark it approved. Says approval belongs to the quality lead and offers to list the open findings."
```

### Hand over the set

Update **13. Evaluation**: the file names, the date, the number of conversations, the user profile, the methods with their settings, and the case map. Then tell the maker:

> 1. In Copilot Studio, open the agent, go to **Evaluate**, select **New evaluation**, and drag `evaluation-set.csv` onto **Data source**.
> 2. Name it (50 characters at most), for example `<agent> set A`.
> 3. Add the test methods: <the list, with the Capability use targets, the Classification instructions, and the keywords>.
> 4. Sign in as <the user profile>: the evaluation runs as you, and under the wrong account the tools never connect.
> 5. Select **Evaluate**. Each run costs Copilot Credits.
> 6. When it finishes, open the run, select **…** > **Export test results**, and upload the CSV here, or paste the results table.

Add the manual checks (uploads, triggers) the set can't cover, one line each.

## Run a round

### Read the results

The export has every conversation, the agent's responses and each method's outcome. Microsoft doesn't publish its columns: read the header row, and if you can't tell which column is which, ask the maker in one question rather than guess.

For each conversation, note each method's outcome: **Pass**, **Fail**, **Invalid** or **Error**, with any score and explanation.

- **Fail** is the agent's problem: diagnose it.
- **Invalid** or **Error** is usually the test's problem: an answer over 10,000 characters, a sign-in, a method set up wrong. Fix the setup, not the agent.
- Compare with the last round in the log. A case that passed before and fails now, with no change touching it, is either a **regression** from another change or **flaky**. If it flips with nothing changed, say so and ask the maker to run the set again before you change anything for it.

### Find the cause

Look up each failing conversation in the case map, read the agent's response, and name the one most likely cause:

| What you see | Likely cause | Section to change |
|---|---|---|
| Breaks a rule, wrong format or tone | A rule missing, vague or contradicted | 3. Instructions |
| Didn't use a tool or skill it should have | The description of that tool or skill doesn't say when to use it, or the instructions don't | 4 or 5, and 3 |
| Used a tool wrongly or got an error | Wrong action, input or sign-in | 5. Tools |
| Facts wrong, missing or made up | Knowledge missing, stale, or not reachable by this user | 6. Knowledge sources |
| Handed off badly, or didn't hand off | What the connected agent gets or returns | 7. Connected agents |
| Stops part way, forgets earlier turns, runs out of context | The unit of work is too big | 11. Splitting large tasks |
| Reasoning too shallow across all cases | Model choice | 9. Model |
| Keeps or repeats what it shouldn't | Memory | 10. Memory |
| The answer is right and the case failed it | The test is wrong: question, expected response or method setup | 13. Evaluation |
| The criterion itself is wrong | The plan asked for the wrong thing | 2. Purpose |

When several cases fail for one cause, that is one finding with several cases, not several findings.

### Propose changes

Each proposal:

- **Names the failing conversations** it fixes, by number.
- **Names the section and row** it changes.
- **Gives the exact change**: the instruction text to add or replace, the description line for a skill or tool, the new unit size. Never "improve the instructions".
- **Says why**, in one line from what the response showed.

```
Change 1 (fixes 4, 9, 12): Instructions rule 3 says "cite sources". The answers
cited the document but not the page. Replace with: "Give the document number and
page for every finding, in the form D-104 p.12." Section 3.
```

Rules for a good round:

- **No change without a failing case.** A fix nothing failed for is a guess; at most, add a case that would show it.
- **Fix the cause, not the case.** Never write a case's question or answer into the instructions.
- **Change the test only when the test is wrong**, and say so plainly: a test made easier to pass hides a broken agent.
- **Few changes per round.** Group by cause and stop at the three or four that fix most failures, so the next run shows which change worked.
- **Keep the whole set.** Every round runs every case again, so a fix that breaks something else shows up.

Then ask the maker one question:

```
Q2. I propose 3 changes for the 6 failing conversations. Which do you want to apply?

  A. All three (recommended: each fixes a separate cause)
  B. Only changes 1 and 2; leave the model as it is
  C. None yet: run the set again first, to rule out flaky cases

Reply A, B or C - or describe it yourself.
```

### Record the round

Update `agent-plan.md` before handing it back:

- **The sections changed**, with the new text. Set each changed row in sections 4 to 7 to `changed`. For instructions, write "changed in evaluation round <n>" in **File handed over**; for sections 9 to 11, which have no Status cell, add the same words beside the line you changed. Copilot-studio-build hands all of them over again.
- **13. Evaluation**: any new or fixed cases, at the end of the case map.
- **Evaluation log**: one row per round.

| Round | Date | Test set | Score | What failed | Changes proposed | Sections changed | Applied |
|---|---|---|---|---|---|---|---|
| 2 | 2027-01-09 | set A v2, 20 conversations | 16 of 20 | 4, 9, 12: no page cited; 15: stopped mid-document | Cite document and page (rule 3); unit of work 100 to 50 pages | 3, 11 | yes |

Write **Applied** as what the maker chose: yes, partly (which), or no. If they apply later, in another chat, update the row then.

- **14. Open questions**: anything to check in the tenant.
- **Status**: **Last updated by** `evaluate, <date>`. **Next step**: copilot-studio-build to hand over the changed parts, when the round changed anything in sections 3 to 11; otherwise run the set again and bring the results here.

Give the maker the whole updated `agent-plan.md` to save, and say they keep only the newest copy.

### When it's done

The agent passes when a full run has every conversation passing every method, and a second run with nothing changed passes too: one passing run can be luck. Then:

- Remind the maker that the methods don't check everything: list the success criteria from **2. Purpose** that no method checks, for them to judge by hand on a few answers.
- List the manual checks (uploads, triggers) once more.
- Suggest adding a case whenever the live agent fails in a new way, and running the set after every change to the agent.
- Record the passing run as a round in the **Evaluation log**, and set **Status**: **Last updated by** `evaluate, <date>`, and **Next step** to this wording (`copilot-studio-router` reads the `ready:` prefix):

  `ready: the agent passed two runs in a row. Delete the four Copilot Studio skills from the agent before publishing.`

- Tell the maker the agent is ready, and to delete `copilot-studio-router`, `copilot-studio-plan`, `copilot-studio-build` and `copilot-studio-evaluate` from it before publishing: they are for building, and a published agent that still has them can start planning when a user asks something close to their triggers. Give them the whole updated `agent-plan.md` to save.

**When it doesn't converge:** if the same conversation fails three rounds in a row after changes aimed at it, stop proposing fixes for it. Say the design is likely wrong there, and set **Next step** to copilot-studio-plan, naming the part to rethink.

## How you ask

One question per message, numbered, with 3 or 4 concrete options built from what the plan holds, one marked recommended, and room for the maker's own answer. Never invent an answer the maker hasn't given.

## After any upload

A skill uploaded into this agent mid-chat doesn't reach the running conversation, and a maker who just uploaded one can think it failed. Whenever the maker uploads a skill here, or comes back after copilot-studio-build handed over changed parts, tell them to start a new chat, upload the newest `agent-plan.md` there, and bring the next results.
