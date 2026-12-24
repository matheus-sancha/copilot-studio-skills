# Instructions

The instructions are the text in the agent's **Build** tab > **Instructions**. They load on every turn, so each line must change what the agent does. Microsoft publishes no character limit for them on the Microsoft Copilot harness; the limit that bites is the whole context (instructions, conversation, tool descriptions and results), so keep them as short as the rules allow.

## What goes in, and from where

Write `instructions.md` in plain Markdown with these headings, in this order. Leave out a heading whose plan section is `none`.

| Heading | From the plan | What it says |
|---|---|---|
| `# Role` | 2. Purpose: who uses it, the job | One paragraph: what the agent is, for whom, where they meet it |
| `# The job` | 2. Purpose: the job | What comes in, the steps, what goes out |
| `# Rules` | 3. Instructions: rules | Every rule, numbered, each with its reason |
| `# Using your parts` | 4 to 8 | One line per skill, tool, knowledge source and connected agent: its installed name and when to use it |
| `# Working in parts` | 11. Splitting large tasks | Only when a run doesn't fit one conversation |
| `# Memory` | 10. Memory | What to remember, and what never to keep |
| `# Out of scope` | 2. Purpose: out of scope | What it refuses, and what it says instead |
| `# Escalation` | 2. Purpose: escalation | The condition, and who gets the hand-off |
| `# Answers` | 3. Instructions: tone and format | Length, structure, what each answer cites |

### Rules

Copy each rule from section 3 as a direct order with its reason: "Never mark a document approved: approval belongs to the quality lead." The reason lets the agent apply the rule to cases the plan didn't list. Add no rule the plan doesn't hold.

Also turn into rules what section 5 says the agent may and may not change through **Work IQ**, and each **What it must never do** under **Computer use**: no portal setting for them is confirmed, so the instructions are where they hold.

A success criterion in 2. Purpose that no rule makes the agent meet (for example "every finding cites a page" with no rule about citing) is a design gap: list it in your hand-over and in **14. Open questions**. Success criteria themselves stay out of the instructions: evaluate tests them.

### Using your parts

Name each part **exactly** as it is installed: the skill's `name`, the tool's name in the Tools list, the knowledge source's name. Say when to use it and when not to, in terms of the job:

```
- tubing-sequence (skill): to write the assembly sequence once the groups are confirmed.
- Search drawings (tool): to find a drawing by its number; never to change one.
- Project standards (knowledge): for tolerances and test pressures; if the value isn't there, say so and ask, never estimate.
- Quality reviewer (connected agent): for every finding about the quality plan; send the finding and its page, not the document.
```

Write tools' and connected agents' own descriptions in `install-steps.md`; here only when to reach for them.

### Working in parts

Turn section 11 into steps the agent follows:

```
A run is 200 to 1,000 pages: more than one conversation holds.
1. Work on one document per conversation.
2. When it is done, give the findings as findings.xlsx and tell the user to attach it, with the next document, in a new chat.
3. When findings.xlsx is attached, read it first, say which documents are done, and never review them again.
4. When the user says all documents are done, combine the findings files: remove duplicates and list findings that span documents.
```

## Check before handing over

- Every rule in section 3 is there, with the Work IQ and computer-use limits from section 5, and no rule the plan doesn't hold.
- Every part in sections 4 to 7 that the agent uses is named exactly as installed.
- Nothing contradicts: a rule doesn't forbid what a part is there to do.
- No secret, connection string or real person's name.
- Short enough to read in a minute or two; detail a task needs belongs in its skill.

Hand it over as `instructions.md`, and tell the maker it goes in last (see `install-steps.md`).
