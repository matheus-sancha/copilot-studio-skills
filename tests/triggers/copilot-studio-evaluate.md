# Trigger list: copilot-studio-evaluate

Prompts to type in a new chat of an agent that has all four skills installed. Each prompt under **Must fire** must activate `copilot-studio-evaluate`; each under **Must not fire** must activate another skill or none. Record the result on the release PR (spec #29, testing decisions).

## Must fire

1. Here's my agent-plan.md. The agent is built, can you write the test set for the Evaluate tab?
2. How do I know if my agent actually works? I want to test it before I share it.
3. I ran the evaluation, here are the results. 6 out of 20 failed.
4. (uploads an exported results CSV) these are my eval results, what do I fix?
5. make me test cases for my document review agent
6. Conversation 7 keeps failing on Compare meaning, why?
7. I applied the changes you proposed last time and re-ran it, 18 of 20 pass now.
8. Build an evaluation CSV I can import into Copilot Studio.
9. My agent ignores its rule about citing pages. Can you check that with a test and fix it?
10. Which test methods should I add to my evaluation?

## Must not fire

1. I want an agent that reviews our engineering documents. Where do I start? (router)
2. Is what I need an agent, a workflow or an app? (router)
3. Help me design the agent: what tools and knowledge does it need? (plan)
4. Write the instructions and the custom skills from my plan. (build)
5. Package this STEP reader skill into a zip for my agent. (build)
6. Give me the steps to add a SharePoint knowledge source. (build)
7. Evaluate whether we should use Copilot Studio or Power Automate for this. (router or none)
8. Write a unit test for this Python function. (none)
9. What is the weather in Lisbon today? (none)
10. Review this supplier's quality specification and list the gaps. (none: that is the task of the maker's agent, not a test of it)
