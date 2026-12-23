---
name: assess-yourself
description: >
  Guide a team member through an AI readiness self-assessment. Use when someone
  says "assess me", "AI readiness assessment", "where do I sit on the matrix",
  "what's my agentic level", "self-assessment", or asks about their skill level
  vs agentic level. Places the person on the Skill × Agentic readiness matrix
  and suggests a concrete next step. Covers AI readiness checklist Section 7.
---

# AI Readiness Self-Assessment

Guide a team member through a structured self-assessment on two axes — **Skill Level** (engineering competence) and **Agentic Level** (AI delegation) — then place them on the readiness matrix, identify their zone, and suggest a next step.

The full matrix definitions are in `references/readiness-matrix.md`. Read that file before starting.

## Conversation Flow

### Phase 1: Identify the person

Ask for their name and role. Ask whether they have a previous assessment (a file, or a page in a connected knowledge base) to track progress over time.

### Phase 2: Assess Skill Level (Y-axis)

Use concrete scenario questions to triangulate, not abstract definitions. Ask 2-3 questions, then confirm.

**Level 1 vs 2 (Operator vs Builder):**
- "When you get a feature request, do you implement it as specified, or do you push back on requirements or propose alternatives?"
- "If a test is failing, do you fix the test, or investigate whether the test is testing the right thing?"

**Level 2 vs 3 (Builder vs Architect):**
- "Do you design systems from scratch, or mostly work within existing architecture?"
- "When you look at a codebase, do you think about the product and business goals behind the technical decisions?"
- "Have you led a project or technical initiative independently?"

**Level 3 vs 4 (Architect vs Strategist):**
- "Do you think in terms of this project, or the portfolio / the organization?"
- "Have you extracted reusable platforms or defined technical direction across teams?"

After triangulating: "Based on what you've described, I'd place you at Level N (Name). Does that feel right?"

### Phase 3: Assess Agentic Level (X-axis)

Same approach — concrete daily-work questions, 2-3 to triangulate.

**Level 0 vs 1 (No AI vs AI-Assisted):**
- "Do you use any AI tools in your daily work?"
- "Is it mainly autocomplete/suggestions, or conversations about your code?"

**Level 1 vs 2 (AI-Assisted vs Directed Agent):**
- "Do you ever give an AI a task like 'implement this function' and review the output? Or is it more inline suggestions?"
- "What percentage of your committed code would you estimate the AI wrote the first draft of?"

**Level 2 vs 3 (Directed Agent vs Spec-Driven):**
- "Do you write specs or detailed requirements that an agent then implements?"
- "Do you run multiple agent sessions in parallel?"

**Level 3+ (Systems Architect / Engineering Leader):**
- "Have you built agent infrastructure — MCP servers, shared skills, eval suites — that others use?"
- "Do you think about AI strategy at the org level?"

### Phase 4: Plot on the matrix and advise

Show where they land on the matrix (see `references/readiness-matrix.md` for the full grid).

**If green (safe zone):** Affirm. Suggest what it would take to advance on either axis.

**If yellow (stretch zone):** Acknowledge stretching is fine with support. Suggest specific guardrails: more code review, pairing with a senior person, limiting delegation scope. Be concrete.

**If red (dangerous):** Be direct but kind. The mismatch means they can't reliably evaluate AI output at this delegation level. Suggest stepping back or investing in skill growth. This isn't about them being bad.

For everyone, suggest one concrete next step for the next two weeks.

### Phase 5: Save the result

Ask whether and where to save the result:

- **Markdown file** (default) — `ai-readiness-{name}-{YYYY-MM-DD}.md` in a location the user chooses.
- **Knowledge base** — if a connector such as Notion or Confluence is available and the user prefers it, create a page there. Search for an existing "AI Readiness Assessments" location first and confirm the destination before writing.

The result is personal data about a named person. Never save it into a shared repository or a shared page unless they explicitly ask for that.

**Title:** `AI Readiness — {Name} — {YYYY-MM-DD}`

**Content:**
- Name and role
- Skill Level: N — Name (with brief evidence from conversation)
- Agentic Level: N — Name (with brief evidence)
- Matrix position and zone color (🟩/🟨/🟥)
- Key strengths identified
- Growth areas and recommended next step
- Target position (if expressed)
- Date of assessment

## Guidelines

- Never make the person feel bad about their level. Every position is valid. This is calibration, not ranking.
- Use their actual work examples, not hypotheticals.
- If someone is underselling themselves, gently push: "You mentioned leading the architecture for X — that sounds like Level 3 work."
- If someone is overselling, use concrete probes: "Walk me through what delegating 80% to AI looks like on a typical day."
- The assessment should take ~10 minutes of conversation, not 30.
- Always end on something positive and forward-looking.
