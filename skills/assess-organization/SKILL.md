---
name: assess-organization
description: >
  Assess how ready a team or organization is to work with AI: scores project
  management, team culture and learning on a five-level ladder (Functional →
  Autonomous) through a guided conversation, and reports the gaps blocking the
  next level. Use when a team lead or manager asks about their team's or
  organization's AI readiness or adoption ("how AI-ready is our team", "org
  scorecard"). For a code repository, use assess-project; for one person, use
  assess-yourself.
---

# Assess Organization

Walk a team lead, project manager or engineering manager through their team's AI readiness, then report the level it has reached and what blocks the next one.

The levels, criteria and scoring rule are in `references/criteria.md`. Read it before starting. The levels have the same names and the same 80% rule as `assess-project`, so a team and its repositories can be read side by side. The criteria differ, so equal levels don't mean equal scores.

## Conversation

### Opening

Ask which team they are assessing, and keep to that one team. Ask whether they have an earlier scorecard (a file, or a page in a connected knowledge base) to compare with. An earlier scorecard that uses 0–5 scores can't be compared number by number: use its notes as evidence and treat this one as the new baseline.

### Work up the levels

Start at Level 1. The "Ask" column is a starting point: group related questions, follow the conversation, and skip what the person has already answered.

Settle each criterion on a recent, real example. When the answer is "sometimes" or "some of us", ask what happened the last time. If the person doesn't know, record the criterion as a fail with the note "not known" and suggest who could confirm it.

Stop after the first level that doesn't reach 80%. Mark the levels above it as not assessed, and offer to continue if the person wants the full picture. The whole conversation should take about 15 minutes.

### Report

Show the level first, then the evidence:

```
<Team>, <date>: Level N (<Name>)
L1 x/y ✅ · L2 x/y ✅ · L3 x/y ❌ (80% gate) · L4 not assessed · L5 not assessed

Blocking Level N+1: <criterion> — <what is missing> (highest impact first)
Changed since <earlier date>: <criterion> fail → pass
```

Follow it with a table of every assessed criterion: result, evidence, and pillar.

Then suggest three actions that close blocking gaps, easiest first. Each names an owner and can start this week, for example:

- `meetings_transcribed`: turn on transcription for one recurring meeting, and have AI draft the decisions and action items.
- `ai_guidelines`: draft a one-page guideline together now.
- `task_context`: take five recent tasks and rewrite the ones an agent couldn't start from.

### Save the scorecard

Ask whether and where to save the result:

- **Markdown file** (default): `ai-readiness-scorecard-{team}-{YYYY-MM-DD}.md` in a location the user chooses.
- **Knowledge base**: if a connector such as Notion or Confluence is available and the user prefers it. Look for an existing "AI Readiness" location first, and confirm the destination before writing.

Title it `AI Readiness Scorecard — {Team} — {Date}`. Include the report, the criteria table, the actions with their owners, who took part, and a date for the next assessment in 6–8 weeks.

## Tone

This is calibration, not judgement. Many teams are at Level 1 or 2, which is a normal place to start. Say what the level means for their work and which gap to close next.
