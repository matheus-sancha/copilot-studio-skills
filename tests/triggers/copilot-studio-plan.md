# Trigger list: copilot-studio-plan

Run each prompt in a new chat of a test agent that has all four skills installed (spec #29, test level 2). A "must fire" prompt passes when the agent starts the plan interview (a numbered Q1 with options). A "must not fire" prompt passes when this skill does not start; the skill named after it is the one expected instead, where there is one. Record the result on the release PR.

## Must fire

1. I want to design an agent that reviews engineering documents against the project requirements. Can you plan it with me?
2. Help me plan a Copilot Studio agent that turns a 3D model into an assembly sequence.
3. The router said this is an agent plus a workflow. Let's design it.
4. Here is my agent-plan.md. Section 1 is filled in; plan the rest.
5. Our evaluation round showed the agent runs out of context on big document sets. Redesign how it splits the work. (agent-plan.md attached)
6. I need a workflow that saves each review finding to a SharePoint list. Write me the build brief for it.
7. What tools, knowledge sources and connected agents should my document review agent have?
8. Interview me about the agent I want to build, one question at a time.

## Must not fire

1. Is this an agent, a workflow or an app? I want to get an email when a supplier sends an invoice. (copilot-studio-router)
2. Here is agent-plan.md. Write the instructions and the custom skills for it. (copilot-studio-build)
3. Package this STEP reader skill into a zip I can upload. (copilot-studio-build)
4. Write an evaluation set for my agent from this plan. (copilot-studio-evaluate)
5. Here are my evaluation results. What should I change? (copilot-studio-evaluate)
6. Summarise this PDF for me.
7. How do I add a SharePoint knowledge source in Copilot Studio?
8. Plan my week: I have three meetings and a report due Friday.
