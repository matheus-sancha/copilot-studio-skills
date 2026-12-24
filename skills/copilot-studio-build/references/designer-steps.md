# Designer steps for workflows and apps

For each `### Build brief: <name>` the work list holds, hand over one file, `build-brief-<name>.md`. The workflow or app is built in Microsoft's designer: you give the brief and the steps there, never a workflow definition or app code to import (none is documented).

## The file

```
# Build brief: Monday revision pickup

<the brief block from section 12, copied as it stands>

## Option A: describe it to Copilot Studio (recommended for a first draft)
<the builder prompt>

## Option B: build it step by step in the designer
<the designer steps>

## Check it
<a run with made-up data, and what to look for>
```

### The builder prompt

Copilot Studio's home page takes a description and drafts a workflow, an agent or both, asking questions along the way. Write the prompt from the brief: the goal, what starts it, each input and output with its type, the steps in order, and the connectors. Tell the maker to answer its questions from the brief, open the draft from its card, and compare it step by step with Option B before publishing: a draft that skips a step or adds one is fixed in the designer.

## Workflows

Workflows are preview on this harness.

1. **Workflows** > **New workflow**.
2. **Trigger:**
   - Called by the agent (the brief's **Started by** says the agent calls it): the **When an agent calls the workflow** trigger. Add one input per brief input, with its name and type. Learn names it both "...calls the flow" and "...calls the workflow": use the one the designer shows.
   - Otherwise: the brief's event, schedule or manual trigger.
3. **Actions:** one per brief step, in order, each naming its connector and action from **Connectors and data**. Each connection is signed in as the brief says.
4. **Respond to the agent**, for an agent-called workflow: one output per brief output, with its name and type. The agent can't wait long (100 seconds or 5 minutes: "check in your tenant"), so a step that can run longer goes after the response, or in a second workflow the first one starts.
5. **Save**, test with the **Run** icon and made-up inputs, then **Publish**.
6. For an agent-called workflow: it now appears under the agent's **Build** > **Tools**; set its name and description as section 5 of the plan says (see `install-steps.md`).

## Apps

Copilot Studio apps are preview, and what each tenant offers varies.

1. Describe the app on the Copilot Studio home page, from the brief: who uses it, the screens, each field with its type, and the data behind it (a SharePoint list, a Dataverse table).
2. Review the draft in the live preview; ask for changes in **Ask for follow-up changes** until every brief output is on a screen.
3. Test it as a user would, then publish and share it.
4. Sharing an app doesn't share its data: give each user access to the list or table as well.

How an app and an agent are joined is not documented: if the brief's **How the agent uses it** relies on it, that line is "check in your tenant", and the app and the agent meet through shared data (the agent reads the list the app writes).

## Then

In the plan, the brief's **Designer steps** becomes `handed over on <today>` and its **Status** `handed over`. When the maker says it is built and published, **Status** becomes `installed`, and the workflow's tool row in section 5 too.
