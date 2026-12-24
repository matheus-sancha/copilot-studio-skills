# The `agent-plan.md` format

`agent-plan.md` is the one file the four skills pass between them (spec [#29](https://github.com/matheus-sancha/copilot-studio-skills/issues/29)). The router starts it with the need, the plan skill writes the design, build and evaluate read and update it, and the maker saves the newest copy and uploads it again at the start of every new chat. Nothing else carries the design from one conversation to the next.

The blank template is [`templates/agent-plan.md`](../templates/agent-plan.md). A skill either embeds it in its `SKILL.md` or bundles a copy in its own `references/` folder, because an uploaded skill carries only its own files.

## Rules every skill follows

- **Read it first.** If the maker uploaded `agent-plan.md`, read it before asking anything, and don't ask again for what it already holds.
- **Hand it back.** Before handing over, update the sections the skill owns, set **Status**, and give the maker the whole file to save. The maker keeps only the newest copy.
- **Keep every heading.** Skills find a section by its heading, so headings keep their exact text and number. A section that doesn't apply says `none`; it is never deleted. A skill may add rows and items, never new top-level sections.
- **Mark what isn't verified.** A fact the skills can't confirm (the open points of [#28](https://github.com/matheus-sancha/copilot-studio-skills/issues/28)) is written as "check in your tenant", never as fact, and listed in **14. Open questions** until the maker confirms it.
- **No secrets.** Connection names and sign-in types go in the plan; passwords, keys and connection strings never do.
- **Keep it short.** The file is read whole in every chat and counts against the agent's context. Record decisions and summaries, not pasted documents or full evaluation exports.

## Status values

Every row that becomes something the maker installs or builds (a skill, tool, knowledge source, connected agent, trigger or build brief) has a **Status** cell, with one of these values:

| Value | Means |
|---|---|
| `planned` | Plan named it; nothing handed over yet |
| `handed over` | Build gave the maker its file or its steps |
| `installed` | The maker said it is in the agent |
| `changed` | Evaluate changed it after a round; build hands it over again |

Sections 3 and 9 to 11 have no **Status** cell. When evaluate changes one of their lines, it writes `changed in evaluation round <n>` beside it (in section 3, in **File handed over**). Build acts on that marker, then replaces it with `rebuilt after evaluation round <n>`, so that a skill reading the plan later sees the change as handed over.

## Sections

"Writes" means the skill that fills the section; "updates" means a skill that changes it later; "reads" means a skill that needs it to do its job.

| Section | What goes in it | Writes | Updates | Reads |
|---|---|---|---|---|
| **Status** | Format version (`1`), the skill that last updated the file and when, and the next step: which skill to run and what to ask it, or `ready: …` (evaluate, on a pass) or `none: …` (build, for a plan with no agent part) when no skill is next | every skill | every skill | every skill |
| **1. Need** | Whether the need is an agent, a workflow, an app or a mix; the need in the maker's words; and the list of parts, each pointing to where it is planned | router | plan: fills it when empty (the maker started at plan) and updates it if the interview changes the split | plan, build |
| **2. Purpose** | Who uses the agent and where; the job it does, what goes in and what comes out; what is out of scope; when it escalates and to whom; numbered success criteria a person can check on one answer | plan | evaluate, when a round shows a criterion was wrong | build, evaluate |
| **3. Instructions** | The rules the agent's instructions must state, the tone and format of answers, and which instructions file was handed over | plan (rules, tone) | build (file handed over), evaluate (rules changed by a round) | build, evaluate |
| **4. Custom skills** | One row per skill: name (lowercase-hyphen, per the [skill contract](research/copilot-studio-skill-contract.md)), what it is for, whether it is written new or an existing skill packaged (such as the MS-Skills STEP reader), `.md` or `.zip`, any scripts, status | plan | build (status), evaluate (changes) | build, evaluate |
| **5. Tools** | Five subsections, one per tool type: **Connectors**, **MCP servers**, **Workflows** (each pointing to its build brief in section 12), **Work IQ**, **Computer use**. Each says what the tool is for and what sign-in it needs | plan | build (status), evaluate (changes) | build, evaluate |
| **6. Knowledge sources** | One row per source: what it is, its type (files, SharePoint, a website, Dataverse), what the agent uses it for, its size, who can read it, status | plan | build (status), evaluate (changes) | build, evaluate |
| **7. Connected agents** | One row per agent the plan hands work to: what it is for, what it gets, what it returns, status | plan | build (status), evaluate (changes) | build, evaluate |
| **8. Triggers** | One row per event that starts the agent without a person typing: the event, what it starts, what it passes in, status | plan | build (status) | build, evaluate |
| **9. Model** | The model and the property of the task that drives the choice | plan | evaluate, if a round points to the model | build |
| **10. Memory** | What the agent remembers across conversations and where, and what it must never keep | plan | evaluate (changes) | build, evaluate |
| **11. Splitting large tasks** | Whether one run fits in one conversation; if not, the unit of work, how many units per conversation, where each unit's result is kept, how the next conversation picks up, and how results are combined | plan | evaluate, when a round runs out of context | build, evaluate |
| **12. Build briefs** | One `### Build brief: <name>` block per workflow or app: kind, goal, what starts it, inputs, outputs, steps, connectors and data, how the agent uses it, whether designer steps were handed over, status | plan | build (designer steps, status) | build |
| **13. Evaluation** | The test set handed over, the user profile to run it under, and what the set covers. Below it, the **Evaluation log**: one row per round with its date, test set, score, what failed, the changes proposed, the sections they changed and whether the maker applied them | evaluate | evaluate (one log row per round) | evaluate, plan when redesigning |
| **14. Open questions** | Questions still to answer and facts to check in the tenant, removed once answered | plan | any skill | every skill |

## How the sections map to the spec

The spec's Plan decision names instructions, custom skills, tools (connectors, MCP, workflows, Work IQ, computer use), knowledge sources, connected agents, triggers, model, memory, how a task larger than one conversation is split, and a build brief per workflow or app: sections 3 to 12, in that order, with purpose in section 2. Its Evaluate decision names the evaluation set and a record of each fix round: section 13 and its log. The router's classification is section 1.

## Example: one log row

For the document-review agent, with synthetic documents:

| Round | Date | Test set | Score | What failed | Changes proposed | Sections changed | Applied |
|---|---|---|---|---|---|---|---|
| 1 | 2027-01-08 | evaluation-set v1, 20 conversations | 14 of 20 | Answers on the BOM check cited no page; two runs stopped mid-document | Instructions must cite the page for every finding; unit of work cut from 100 to 50 pages | 3, 11 | yes |
