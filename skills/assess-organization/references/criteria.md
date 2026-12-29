# Organization readiness criteria

Five levels, scored the way `assess-project` scores a repository:

- Each criterion is **pass**, **fail** or **not applicable**. Partly done, or done by some people only, is a fail unless the criterion says otherwise.
- Every team starts at Level 1. Passing at least 80% of a level's applicable criteria unlocks the next level: 4 of 5, or all of them when 4 or fewer apply.
- A level counts only when every level below it is unlocked. Level 5 is the top, so its own criteria are reported but unlock nothing.

## Level 1: Functional

Work is written down and people have started using AI.

| Criterion | Pillar | Passes when | Ask |
|---|---|---|---|
| `tasks_tracked` | Project management | All work is tracked as written tasks in one shared tool | Where does your team's work live? Is anything tracked only in chat or in someone's head? |
| `decisions_recorded` | Project management | Decisions and action items from meetings are written down where the whole team can find them | Where would I find what was decided in last week's meeting? |
| `ai_tools_available` | Team culture | Everyone on the team has access to approved AI tools | Which AI tools can everyone use today? Who doesn't have access? |
| `ai_used_in_real_work` | Team culture | At least some team members use AI in real work every week | Who used AI for real work last week, and for what? |
| `sharing_space` | Learning | A shared channel or page for AI tips exists and had a post in the last month | Where does the team share AI discoveries? When was the last post? |

## Level 2: Documented

The team's way of working is written down well enough for a person or an agent to follow.

| Criterion | Pillar | Passes when | Ask |
|---|---|---|---|
| `task_context` | Project management | Most tasks carry enough context and acceptance criteria to start without follow-up questions | Pick a recent task. Could someone new, or an AI agent, start it as written? |
| `meetings_transcribed` | Project management | Recurring team meetings are recorded and transcribed automatically | Are your meetings transcribed? With what tool? |
| `docs_gaps_known` | Project management | Project documentation has one home, and known gaps or stale areas are listed there | Which docs are out of date? Is that written down anywhere? |
| `ai_guidelines` | Team culture | Written guidelines say when and how to use AI, including what data must not be shared with it | Do you have written AI guidelines? What do they say about client data? |
| `learning_time` | Learning | The team has regular, scheduled time to explore AI tools | When is your next scheduled time to try new AI tools? |

## Level 3: Standardized

AI is the team's normal way of working, not a personal habit.

| Criterion | Pillar | Passes when | Ask |
|---|---|---|---|
| `meeting_summaries` | Project management | AI-written meeting summaries are stored in one central place | Where do meeting summaries end up, and who writes them? |
| `reports_drafted` | Project management | Status or cycle reports are drafted by AI from task data, then reviewed by a person | How was your last status report produced? |
| `ai_by_default` | Team culture | Most of the team uses AI daily, and not using it is the exception | What share of the team uses AI every day? What holds the others back? |
| `agentic_practice` | Team culture | Most people who write software hand scoped tasks to agents and review the output, rather than using only autocomplete or chat | Who gives whole tasks to tools like Claude Code or Cursor? |
| `findings_shared` | Learning | In the last month, someone tried a new AI capability and showed the team what they learned | Who last tried something new with AI, and how did the team hear about it? |

## Level 4: Optimized

Routine coordination is automated, and the team measures and improves how it uses AI.

| Criterion | Pillar | Passes when | Ask |
|---|---|---|---|
| `tasks_proposed` | Project management | Action items from meetings or chat are turned into proposed tasks automatically | What happens to an action item after the meeting ends? |
| `status_automated` | Project management | Task status updates come mostly from work events (commits, pull requests, deploys) rather than manual updates | Who moves tasks between statuses? |
| `usage_tracked` | Team culture | AI tool usage is tracked, and the team uses it to find good practices and gaps | Which AI tools are used most? How do you know? |
| `higher_order_focus` | Team culture | Senior people spend most of their time on architecture, review and decisions rather than line-by-line work | What did your most senior person spend last week on? |
| `workflow_reviews` | Learning | Workflows are reviewed for new automation opportunities at least once a quarter | When did you last review a workflow for automation? What changed? |

## Level 5: Autonomous

Agents keep the team's information current, and people steer and approve.

| Criterion | Pillar | Passes when | Ask |
|---|---|---|---|
| `docs_generated` | Project management | Documentation is updated from pull requests, transcripts and other artifacts, with gaps flagged automatically | When a feature ships, what updates the docs? |
| `stakeholder_updates` | Project management | Client or stakeholder updates are drafted automatically and approved by a person before sending | Who writes the first draft of a client update? |
| `risks_surfaced` | Project management | Blockers and risks are raised by automated analysis before someone reports them | How did you learn about your last blocker? |
| `shared_ai_assets` | Learning | Most team members have contributed to a shared library of prompts, skills or workflows | Who has added to your shared prompts or skills? |
| `standards_feedback` | Learning | What the team learns from AI experiments changes its written standards on a regular schedule | What did your last AI experiment change in how you work? |
