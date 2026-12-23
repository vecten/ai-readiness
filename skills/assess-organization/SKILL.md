---
name: assess-organization
description: >
  Walk a team lead or manager through an organizational AI readiness assessment
  covering project management, team culture, and learning practices. Use when
  someone asks "assess our team's AI readiness", "org scorecard", "how AI-ready
  is our project management", "score us on the AI checklist", or wants to evaluate
  non-technical AI adoption. Produces a scored report. Covers
  AI readiness checklist Sections 4 (Project Management), 5 (Team Culture),
  and 6 (Continuous Learning).
---

# Org AI Readiness Scorecard

Walk a team lead through a guided assessment of organizational AI readiness — project management workflows, team culture, and learning practices. Produce a scored report with improvement recommendations.

The checklist items assessed are in `references/checklist.md`. Read that file for the full item list.

## Who This Is For

Team leads, project managers, engineering managers — people with visibility into how the team works, not just the code. This is not a code/repo assessment — use the `assess-project` skill for that.

## Scoring Scale

| Score | Meaning |
|-------|---------|
| 0 | Doesn't exist at all |
| 1 | Awareness exists but nothing implemented |
| 2 | Partially implemented, inconsistent |
| 3 | Implemented for most workflows, some gaps |
| 4 | Well-implemented, consistent across the team |
| 5 | Fully implemented, refined, and continuously improved |

## Conversation Flow

### Opening

Ask which team or project they're assessing. Pin to one team for specificity.

Ask if they've done this before. If so, ask for the previous scorecard (a file, or a page in a connected knowledge base) to track progress.

### Section 4: AI-Driven Project Management

#### 4.1–4.3: Meeting Notes

- "Are your meetings recorded and transcribed? What tool?" (looking for any automatic recorder or transcription tool)
- "Where do meeting summaries end up? Is there one place everyone can find them?"
- "Do action items from meetings become tasks automatically, or manually?"

Score: 0 if not recorded. 1-2 if recorded but summaries not centralized. 3-4 if summaries are stored centrally and actions extracted. 5 if full pipeline automated.

If low, suggest starting with automatic transcription plus an AI-drafted summary and action list for one recurring meeting.

#### 4.4–4.6: Documentation

- "When a feature is built or decision made, does documentation get updated? Or drift?"
- "Can you generate a status report right now from task data? Or would it take manual work?"
- "Are there areas where you know docs are out of date or missing?"

Score: 0 if rarely updated. 1-2 if sometimes but gaps not tracked. 3-4 if process exists. 5 if generated from artifacts with gaps flagged.

#### 4.7–4.9: Task Creation & Tracking

- "When a task is created, does it have enough context for someone to start without follow-up questions?"
- "Would an AI agent be able to pick up one of your tasks and understand what to do?"
- "Is task progress tracked automatically or manually updated?"

Score: 0 if vague/rare. 1-2 if tasks exist but lack context. 3-4 if well-structured with acceptance criteria. 5 if created from multiple sources with full context and auto-status.

#### 4.10–4.12: Reporting

- "How do you currently produce sprint or cycle reports?"
- "Could AI draft a client-facing update from your task tracker data today?"
- "Are blockers and risks surfaced proactively?"

Score: 0 if no regular reporting. 1-2 if manual. 3-4 if partially automated. 5 if AI-generated with proactive blocker surfacing.

### Section 5: AI-Native Team Culture

#### 5.1–5.2: AI Tool Proficiency & Defaults

- "What percentage of your team uses AI tools daily?"
- "Is AI-assisted work the default, or opt-in?"
- "Are there holdouts? What's holding them back?"

Score: 0 if most don't use AI. 1-2 if some individuals opt in. 3-4 if most use daily. 5 if AI-first is default.

#### 5.3–5.4: Agentic Practice & Focus

- "Anyone using agentic tools — Cursor, Claude Code — where AI writes most of the code?"
- "What do your senior people spend their time on? Architecture and review, or line-by-line coding?"

Score based on how many are at Agentic Level 2+ and whether senior people focus on high-leverage work.

#### 5.5–5.6: Guidelines & Tracking

- "Do you have written guidelines for when and how to use AI?"
- "Do you track AI tool usage? Can you tell me which tools and how much?"

Score: 0 if no guidelines. 1-2 if informal. 3-4 if written. 5 if guidelines exist, usage tracked, best practices shared.

### Section 6: Continuous AI Learning & Innovation

#### 6.1–6.3: Learning Time & Sharing

- "Does your team have dedicated time to explore new AI tools? Weekly AI hour, hack time?"
- "Is there a place the team shares AI discoveries? Chat channel, wiki page, demos?"
- "When did someone last try a new AI tool and share what they learned?"

Score: 0 if no learning time. 1-2 if occasional/unstructured. 3-4 if regular with sharing. 5 if structured program.

#### 6.4–6.6: Innovation Loop

- "When did you last review workflows for new AI automation opportunities?"
- "Does your team contribute to an internal AI knowledge base — prompts, skills, workflows?"
- "Do learnings from AI experimentation feed back into standards?"

Score: 0 if never reviewed. 1-2 if ad hoc. 3-4 if regular reviews. 5 if systematic feedback loop.

### Compile the Scorecard

Present a summary table:

```
╔══════════════════════════════════════════════════════╗
║          ORG AI READINESS SCORECARD                  ║
║          Team: {name} — {date}                       ║
╠══════════════════════════════════════════════════════╣
║  4. AI-Driven Project Management      {avg} / 5      ║
║     ├─ Meeting Notes                  {score}         ║
║     ├─ Documentation                  {score}         ║
║     ├─ Task Creation & Tracking       {score}         ║
║     └─ Reporting                      {score}         ║
║                                                      ║
║  5. AI-Native Team Culture            {avg} / 5      ║
║     ├─ Proficiency & Defaults         {score}         ║
║     ├─ Agentic Practice               {score}         ║
║     └─ Guidelines & Tracking          {score}         ║
║                                                      ║
║  6. Continuous Learning               {avg} / 5      ║
║     ├─ Learning Time & Sharing        {score}         ║
║     └─ Innovation Loop                {score}         ║
║  ─────────────────────────────────────────────────   ║
║  OVERALL                              {avg} / 5      ║
╚══════════════════════════════════════════════════════╝
```

### Quick Wins

Suggest 3–5 concrete actions by impact-to-effort ratio. Examples:

- Low meeting notes score → "Paste your next meeting's transcript into your AI assistant and ask for decisions and action items. 5 minutes."
- Low guidelines score → "I can help you write a one-page AI usage guideline right now."
- Low learning time → "Block 1 hour Friday for the team to explore a new AI tool. Calendar it now."
- Low task quality → "Pick 5 recent tasks and check: could an AI agent understand what to do?"

### Save the scorecard

Ask whether and where to save the result:

- **Markdown file** (default) — `ai-readiness-scorecard-{team}-{YYYY-MM-DD}.md` in a location the user chooses.
- **Knowledge base** — if a connector such as Notion or Confluence is available and the user prefers it, create a page there. Search for an existing "AI Readiness" location first and confirm the destination before writing.

**Title:** `AI Readiness Scorecard — {Team} — {Date}`

**Content:** Team name, date, assessor, score table, evidence/notes per subsection, quick wins with priority, comparison to previous scorecard if exists, recommended next assessment date (6–8 weeks).

## Tone

Calibration, not judgment. Many teams score 0–2 — that's expected and fine. Establish a baseline and pick the highest-impact improvements. Keep to ~15 minutes.
