# Trigger list: copilot-studio-build

Run each prompt in a new chat of a test agent on the Microsoft Copilot harness, with all four skills installed (spec [#29](https://github.com/matheus-sancha/copilot-studio-skills/issues/29), test level 2). A "must fire" prompt passes when the activity trace shows this skill ran. A "must not fire" prompt passes when it doesn't; the skill named after it is the one expected instead, where there is one. Prompts are made up (team rule 3). Record the result on the release PR.

## Must fire

1. Here is my agent-plan.md. Build the agent. (attached)
2. Write the instructions and the custom skills from this plan. (agent-plan.md attached)
3. Package this STEP reader skill into a zip I can upload. (skill files attached)
4. Is this skill folder ready to upload to Copilot Studio? Zip it for me. (a .zip attached)
5. Write the designer steps for the Monday revision workflow in my plan. (agent-plan.md attached)
6. How do I install the SharePoint knowledge source and the connectors my plan names? (agent-plan.md attached)
7. The evaluation round changed rule 3 and the unit of work. Hand over the changed parts. (agent-plan.md attached)
8. My plan has a skill row for the DE/PARA sheet. Write that skill.
9. Give me the build brief and designer steps for the inspection app in the plan. (agent-plan.md attached)

## Must not fire

1. I need something that reviews engineering documents. Where do I start? (copilot-studio-router)
2. Interview me about the agent I want to build, one question at a time. (copilot-studio-plan)
3. What tools and knowledge sources should my agent have? (copilot-studio-plan)
4. Write an evaluation set for my agent from this plan. (copilot-studio-evaluate)
5. Here are my evaluation results; what should I change? (copilot-studio-evaluate)
6. Summarise this PDF for me.
7. Build me a spreadsheet of my monthly expenses.
8. Zip these holiday photos into one file.
