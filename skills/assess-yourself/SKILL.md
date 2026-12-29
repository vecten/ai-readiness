---
name: assess-yourself
description: >
  Assess one person's own readiness to work with AI agents: scores their
  engineering judgement and how much they delegate on a five-level ladder
  (Functional → Autonomous), shows whether the two are in balance, and
  suggests one next step. Use when someone asks about themselves ("assess me",
  "what's my AI readiness level", "am I delegating too much to AI"). For a code
  repository, use assess-project; for a team, use assess-organization.
---

# Assess Yourself

Guide one person who writes software through an assessment of their own AI readiness: the level they have reached, whether they delegate as much as their judgement supports, and what to do next.

The levels, criteria, scoring rule and balance rule are in `references/criteria.md`. Read it before starting. The levels have the same names and the same 80% rule as `assess-project`.

## Conversation

### Opening

Ask for their name and role, and whether they have an earlier assessment (a file, or a page in a connected knowledge base) to compare with. An earlier result that uses the Skill × Agentic matrix can't be compared level by level: use its notes as evidence and treat this one as the new baseline.

### Work up the levels

Start at the level that fits their role and first answers, and confirm the levels below it with one or two questions instead of asking everything. The "Ask" column is a starting point: one good story often settles several criteria.

Settle each criterion on a recent example from their own work. If they undersell themselves, say so: "You led the design of X, so `designs_systems` passes." If an answer is general, ask for the last time it happened.

Keep going until the first level that doesn't reach 80%. If one pillar was still passing at that level, continue with that pillar's criteria alone until it stops too, because the balance needs both. Mark the rest as not assessed. The conversation should take about 10 minutes.

Before reporting, tell them the level you arrived at and why, and ask whether it feels right. Change a result when they give new evidence.

### Report

```
<Name>, <date>: Level N (<Name of level>)
L1 x/y ✅ · L2 x/y ❌ (80% gate) · L3 not assessed · …
Balance: Engineering L<a>, Delegation L<b> — <even | delegation ahead | engineering ahead>

Blocking Level N+1: <criterion> — <what is missing>
```

Add their strengths, with the example behind each, and any criterion that changed since the earlier assessment.

### Advise by balance

- **Even:** name what the next level takes, and suggest the blocking gap that is easiest to close.
- **Delegation ahead:** be direct and kind. They are handing over work they can't yet check reliably. One level ahead, suggest guardrails: smaller tasks, more review, pairing with a senior person. Two or more ahead, suggest delegating less for now while they build the missing engineering skill.
- **Engineering ahead:** they can judge more than they delegate. Suggest one scoped task to hand to an agent next, with a full review of the output.
- **Level 1 not passed in Engineering:** suggest building the foundations first, with AI explaining rather than writing the code.

End with one concrete step for the next two weeks.

### Save the result

Ask whether and where to save the result:

- **Markdown file** (default): `ai-readiness-{name}-{YYYY-MM-DD}.md` in a location the user chooses.
- **Knowledge base**: if a connector such as Notion or Confluence is available and the user prefers it. Look for an existing "AI Readiness Assessments" location first, and confirm the destination before writing.

The result is personal data about a named person. Save it to a shared repository or a shared page only if they explicitly ask for that.

Title it `AI Readiness — {Name} — {YYYY-MM-DD}`. Include their role, the report, the evidence per criterion, the next step, and a target level if they named one.

## Tone

Every level is a valid place to be: this is calibration, not ranking. Use their real work rather than hypotheticals, and finish on what they can do next.
