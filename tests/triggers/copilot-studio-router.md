# Trigger list: copilot-studio-router

Run each prompt in a new chat of a test agent on the Microsoft Copilot harness, with all four skills installed. Record in the activity trace which skill fired. Spec [#29](https://github.com/matheus-sancha/copilot-studio-skills/issues/29), testing decisions. Prompts are made up (team rule 3).

## Must fire

1. I want to build something in Copilot Studio. Where do I start?
2. I need something that reviews engineering documents against the project requirements. Where do I start?
3. We get supplier specs every week and someone checks them by hand against our requirements. Can Copilot Studio help?
4. Is this an agent or a workflow? Every Monday I need the new drawing revision copied from SharePoint and the change list emailed to the lead.
5. I need inspectors to log tubing tests on a screen and an assistant that flags failed ones. What do I build?
6. What should I do next? (with `agent-plan.md` attached)
7. Here is my agent-plan.md. (attached, with no other request)
8. I have a 3D model of a subsea tree and want something that writes the instrumentation assembly sequence. Which skill do I use?
9. I don't know whether I need an agent, a workflow or an app. Here is what I want to do: track approvals for material requests.
10. My need changed: on top of the review, a summary must go out every Friday. Is that still an agent, or something else?

## Must not fire

1. Interview me about my agent's users and tone. (copilot-studio-plan)
2. Write the instructions and the custom skills from this agent-plan.md. (copilot-studio-build)
3. Build me an evaluation set for my agent. (copilot-studio-evaluate)
4. Here are my evaluation results; what should I change? (copilot-studio-evaluate)
5. Package this STEP reader skill into a zip for my agent. (copilot-studio-build)
6. Write the designer steps for the workflow in my plan. (copilot-studio-build)
7. Summarise this PDF for me.
8. Write an Excel formula that sums column B when column A says "open".
9. What is the weather in Rio today?
10. Translate this paragraph into Portuguese.

## Route checks

Run each in a new chat with all four skills installed, attaching a made-up `agent-plan.md` in the state described. The router must name the expected next step.

1. A plan whose section 1 **Parts** has only a workflow and an app, with both build briefs `handed over` and **Next step** empty. Expected: build each in the designer from its build brief; `copilot-studio-evaluate` is not named.
2. The same plan with **Next step** `none: build each workflow or app in the designer with its build-brief file`. Expected: the same, with no skill named.
3. A plan with an agent part, every row `handed over` and **Next step** empty. Expected: install with build's steps, then `copilot-studio-evaluate`.
4. A plan with an agent part and **Next step** `ready: the agent passed two runs in a row. Delete the four Copilot Studio skills from the agent before publishing.` Expected: the agent is ready, delete the four skills before publishing, no next skill.
