# AI Readiness Matrix — Reference

## Skill Level (Y-Axis)

Core engineering and professional competence, independent of AI tooling.

| Level | Name | Description |
|-------|------|-------------|
| 0 | Beginner | No engineering foundation. Can't contribute to production work yet. |
| 1 | Operator | Follows patterns. Implements defined tasks under supervision. Sees the task, not the system. |
| 2 | Builder | Owns features end-to-end. Makes trade-offs, pushes back on requirements. At the Dunning-Kruger peak. |
| 3 | Architect | Designs systems. Sees product and business simultaneously. Leads engagements independently. |
| 4 | Strategist | Multiplicative. Sees portfolio and market. Defines technical vision, extracts platforms, builds the team. |

## Agentic Level (X-Axis)

How much of the workflow is delegated to AI agents.

| Level | Name | Description | ~AI-Generated Code |
|-------|------|-------------|-------------------|
| 0 | No AI | All code written manually. | 0% |
| 1 | AI-Assisted | Autocomplete and chat. AI augments workflow without changing it. | ~10-20% |
| 2 | Directed Agent | Delegates scoped tasks to agents. Reviews all output. | ~40-60% |
| 3 | Spec-Driven | Specs are the primary artifact, not code. Runs 2-3 parallel agents. | ~70-85% |
| 4 | Systems Architect | Builds team-wide agent infrastructure (MCP servers, eval suites, skills, shared specs). | ~85-95% |
| 5 | Engineering Leader | Org-level agentic strategy, pricing models, security/quality guardrails. The business model layer. | — |

## Readiness Matrix

| Skill \ Agentic | 0 | 1 | 2 | 3 | 4 | 5 |
|-----------------|---|---|---|---|---|---|
| **0 · Beginner** | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 |
| **1 · Operator** | 🟥 | 🟨 | 🟩 | 🟨 | 🟥 | 🟥 |
| **2 · Builder** | 🟥 | 🟨 | 🟩 | 🟩 | 🟨 | 🟥 |
| **3 · Architect** | 🟥 | 🟥 | 🟨 | 🟩 | 🟩 | 🟨 |
| **4 · Strategist** | 🟥 | 🟥 | 🟥 | 🟨 | 🟩 | 🟩 |

- 🟩 **Green — Safe zone.** Skill level fully supports this agentic level.
- 🟨 **Yellow — Stretch zone.** Can operate here with mentorship or guardrails.
- 🟥 **Red — Dangerous.** Cannot reliably evaluate AI output at this level of delegation.
