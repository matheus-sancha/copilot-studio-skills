# Install steps

`install-steps.md` is the maker's checklist: one numbered section per part, in the order below. Paths were checked on Microsoft Learn on 2026-12-24 for agents on the Microsoft Copilot harness; the portal changes, so the file opens with:

> These steps follow Microsoft Learn as of 2026-12-24. If a button has moved, look for it under the same tab. Steps marked "check in your tenant" rest on facts no one has confirmed yet.

## Each section

```
## 4. Search drawings (connector, plan section 5)

What it is for: find a drawing by its number.
1. Build tab > Tools > Add a tool > Connectors tab > search "SharePoint" > select it.
2. Pick only the action "Get file content". Select Add.
3. Name: Search drawings
   Description: Finds an engineering drawing by its drawing number and returns the file. Use for drawing look-ups only.
4. Connection: each user's own account; users are asked to connect the first time.
Check: in Preview, ask "find drawing D-104" and open the activity trace: it shows Search drawings ran.
When it works, tell me, and I mark it installed in the plan.
```

Every section gives the exact **name** and **description** to type. The orchestrator picks a tool, knowledge source or connected agent by its description, so write it as a skill description: what it does, then when to use it, with no overlap between two parts. Write connection names and sign-in types only, never a password, key or connection string: the maker types those into the portal.

## The order

The agent is the one the maker builds with, and it holds the four build skills. Parts go in so that nothing refers to a part that isn't there yet, and the instructions, which change the chat at once, go in last.

### 1. The agent

If it doesn't exist yet: create it on the Microsoft Copilot harness. What the harness is called in the create-agent flow, and that skill upload works there, is "check in your tenant". A trial licence can build and test but not publish.

### 2. Model (section 9)

**Build** tab > **Model**: pick the model the plan names, or leave the default. Which models are offered is "check in your tenant"; if the planned one isn't there, the maker picks the nearest and says which, and evaluate judges the result.

### 3. Memory (section 10)

**Build** tab > **Memory** (preview): turn it on only if section 10 names something to remember across conversations. What it must never keep goes in the instructions, not here.

### 4. Knowledge sources (section 6), one section each

**Build** tab > **Knowledge** > **Add knowledge**: drop files in the upload area, or pick the source type (**Public websites**, **SharePoint**, **OneDrive for Business**, **Salesforce**, **ServiceNow**, **Azure SQL**; **Advanced** has **Azure DevOps Wiki**, **Azure DevOps Work Items**, **Custom Connector**, **Enterprise websites**), configure it, then **Add** or **Save**. A type that is greyed out is blocked by an admin. A type in the plan that isn't on this list, such as Dataverse, is "check in your tenant". Say who can read the source, from the plan's **Access** cell, and that what each user can see through the agent is "check in your tenant".

### 5. Workflows (section 5, Workflows)

Each workflow is built first, from its `build-brief-<name>.md`, then added as a tool. See `designer-steps.md`.

### 6. Tools (section 5), one section each

- **Connector:** **Build** > **Tools** > **Add a tool** > **Connectors** tab (or search) > select it > pick only the actions the plan names > **Add**. Then sign in, or set it to each user's own connection, as the plan's sign-in cell says. Whether the connector exists in their tenant is "check in your tenant"; a cross icon means a data policy blocks it.
- **MCP server** (preview): **Build** > **Tools** > **Add a tool** > **Add** > **Model Context Protocol (MCP)**. Fill **Name**, **Description**, **Server URL** (the maker has it; it isn't in the plan) and **Authentication**, select **Add**, review the tools it lists and keep only those the plan names, then **Save**.
- **Workflow** (preview): once published, it appears under **Build** > **Tools**. Check its name and description match the plan. Its connector actions run with the calling user's connections. How long the agent waits for it is "check in your tenant" (Microsoft states both 100 seconds and 5 minutes).
- **Work IQ:** on by default, and it can write as well as read. Where to limit what it may change is "check in your tenant"; write the plan's may and may-not into the instructions as rules.
- **Computer use** (preview): where it is added is "check in your tenant". Write the plan's **What it must never do** into the instructions as rules.

### 7. Connected agents (section 7), one section each

The agent to connect must exist and be published first. **Build** tab > **Add a connected agent**, then follow the steps for its kind: a Copilot Studio agent, a Microsoft Foundry agent, an Agent2Agent (A2A) agent, or one built with the Microsoft 365 Agents SDK. Two limits to state:

- One level only: a connected agent can't hand work on to another.
- Handoffs carry a size limit, so send compact data (a finding, a page reference), never a large file; files stay with this agent.

### 8. Custom skills (section 4), one section each

**Build** tab > **Skills** > **Add skill** > **Upload a skill** > drop in `<name>.md` or `<name>.zip`. The portal validates it. If it doesn't appear in the list, the usual causes are a duplicate name, a description that is too long, or `SKILL.md` not at the zip's root.

### 9. Instructions (section 3)

**Build** tab > **Instructions**: replace the text with the whole of `instructions.md` > **Save**. They take effect at once, in the open chat too.

### 10. Triggers (section 8), one section each

Starting the agent on an event, with no one typing, is preview on this harness, and Learn names two routes without the steps. Give both, the first as recommended:

1. **Triggers** (preview) on the agent: where they are set is "check in your tenant".
2. **A workflow that calls the agent:** **Workflows** > **New workflow**, its trigger set to the plan's event (a schedule, a file arriving, a record changing), then a step that calls this agent with what the plan says it passes in. Whether a workflow can call an agent on this harness this way is "check in your tenant".

For each, say how to check it: make the event happen once with made-up data and look at the agent's activity.

### 11. Test once, then evaluate

1. Start a **new chat** in **Preview**.
2. One question per part, as the section's **Check** line says, reading the activity trace for which part ran.
3. Tell build which parts work, so the plan marks them `installed`; then run copilot-studio-evaluate with `agent-plan.md` attached.
4. Before publishing, delete the four build skills: they are build tools, not part of the agent.

Each step costs Copilot Credits.
