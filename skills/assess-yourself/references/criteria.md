# Personal readiness criteria

Five levels, scored the way `assess-project` scores a repository:

- Each criterion is **pass**, **fail** or **not applicable**. It passes on a recent, real example, not on intent.
- Everyone starts at Level 1. Passing at least 80% of a level's applicable criteria unlocks the next level: 5 of 6, 4 of 5, or all of them when 4 or fewer apply.
- A level counts only when every level below it is unlocked. Level 5 is the top, so its own criteria are reported but unlock nothing.

Each level has two pillars. **Engineering** is how well the person can judge a result. **Delegation** is how much work they hand to agents.

## Balance

How much someone can safely delegate depends on how well they can judge the output, so report the balance next to the level. Each pillar gets its own level, counted the same way: it starts at Level 1 and unlocks the next level when at least 2 of its 3 criteria pass (all of them when fewer than 3 apply). Then compare the two pillar levels:

| Balance | Meaning |
|---|---|
| Even | Judgement and delegation support each other |
| Delegation ahead | They hand over work they can't yet check reliably: the risk grows with the gap |
| Engineering ahead | They could safely delegate more: this is unused leverage, not a risk |

## Level 1: Functional

Delivers defined work and uses AI as a helper.

| Criterion | Pillar | Passes when | Ask |
|---|---|---|---|
| `delivers_defined_tasks` | Engineering | Finishes well-defined tasks in a production codebase | Tell me about the last task you finished. |
| `runs_checks` | Engineering | Runs the project and its tests before asking for review | What do you run before you open a pull request? |
| `explains_own_changes` | Engineering | Can explain every part of a recent change, including the parts AI wrote | Take your last change. Was there any part you couldn't explain? |
| `uses_ai_weekly` | Delegation | Uses AI tools in real work every week | What did you use AI for this week? |
| `asks_ai_about_code` | Delegation | Uses AI conversations to understand code or errors, not only autocomplete | When did you last ask AI to explain something? |
| `checks_suggestions` | Delegation | Reads and runs AI suggestions before keeping them | What do you do between getting a suggestion and committing it? |

## Level 2: Documented

Owns features and gives agents written, scoped tasks.

| Criterion | Pillar | Passes when | Ask |
|---|---|---|---|
| `owns_features` | Engineering | Takes features from request to release, including the trade-offs | Which feature did you own end to end? What did you trade off? |
| `questions_requirements` | Engineering | Has pushed back on a requirement or proposed a better option | When did you last change a requirement? |
| `diagnoses_failures` | Engineering | Works out whether the test or the code is wrong before fixing either | Tell me about the last failing test you dealt with. |
| `delegates_scoped_tasks` | Delegation | Hands whole scoped tasks to an agent, not only lines or functions | What was the last complete task you gave an agent? |
| `writes_task_context` | Delegation | Gives the agent written context: goal, constraints and how to check the result | Show me, or describe, a recent prompt for a task. |
| `reviews_all_output` | Delegation | Reads the full diff and runs the checks before merging agent work | How do you review what an agent produced? |

## Level 3: Standardized

Designs systems and works from specs that agents implement.

| Criterion | Pillar | Passes when | Ask |
|---|---|---|---|
| `designs_systems` | Engineering | Has designed a system or major component that is in use | What have you designed from scratch? |
| `links_to_goals` | Engineering | Explains technical decisions by their product or business effect | Why was that the right design for the business? |
| `finds_design_problems` | Engineering | Finds design problems, not only style issues, when reviewing others' work | What was the last design problem you caught in review? |
| `writes_specs` | Delegation | Writes specs that agents implement | Do you write a spec before the agent starts? What is in it? |
| `ai_drafts_most_code` | Delegation | Agents write the first draft of most of their code | How much of your last feature did an agent draft? |
| `uses_shared_setup` | Delegation | Relies on the repository's agent instructions, skills and automated checks instead of explaining them each time | What does your agent know about the project before you type anything? |

## Level 4: Optimized

Raises the quality of other people's work and agents' work.

| Criterion | Pillar | Passes when | Ask |
|---|---|---|---|
| `leads_initiatives` | Engineering | Has led a project or technical initiative independently | What have you led, and what were you accountable for? |
| `sets_quality_bar` | Engineering | Has introduced tests, checks or review rules that others now follow | Which rule or check exists because of you? |
| `grows_others` | Engineering | Has helped someone else take on harder work | Who works at a higher level because of your help? |
| `runs_parallel_agents` | Delegation | Regularly runs several agent sessions at once and still reviews each result | How many agents do you run at once? How do you keep up with review? |
| `builds_shared_tooling` | Delegation | Has built agent tooling that others use, such as skills, MCP servers or evals | What have you built for agents that your team uses? |
| `measures_agents` | Delegation | Compares agent results (quality, cost, rework) and changes the setup because of them | What did you last change in your agent setup, and why? |

## Level 5: Autonomous

Sets direction for several teams and for agents that run on their own.

| Criterion | Pillar | Passes when | Ask |
|---|---|---|---|
| `sets_direction` | Engineering | Sets technical direction followed by more than one team | Which of your decisions do other teams follow? |
| `extracts_platforms` | Engineering | Has turned repeated work into a platform or product that several projects use | What have you built once that many projects reuse? |
| `owns_outcomes` | Engineering | Answers for technical risk across projects, including what agents may ship | Who answers when an agent's change breaks production? |
| `unattended_agents` | Delegation | Runs agents that start on triggers or schedules, with a person approving the result | Which of your agents run without you starting them? |
| `sets_guardrails` | Delegation | Has defined security and quality limits for agents that several teams use | What are agents not allowed to do in your organization? Who decided? |
| `drives_ai_strategy` | Delegation | Shapes how the organization invests in and works with AI | What changed in your organization's AI approach because of you? |
