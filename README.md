# AI Readiness

Agent skills that assess how ready you are to work with AI agents, at three levels: a project, an organization, and yourself. Each one ends with concrete next steps, not just a score.

## Skills

| Skill | Assesses | Who it's for | Result |
|-------|----------|--------------|--------|
| `assess-project` | A code repository: documentation, agent setup, development lifecycle | Engineers | Score per checklist item (0–5) with evidence, then guided fixes |
| `assess-organization` | A team's project management, culture, and learning practices | Team leads, managers | Scorecard (0–5) with quick wins |
| `assess-yourself` | Your engineering skill and how much you delegate to agents | Anyone writing software | Position on a Skill × Agentic matrix, with one next step |

## Installation

### Claude Code

```
/plugin marketplace add vecten/ai-readiness
/plugin install ai-readiness@vecten-ai-readiness
```

### Other agents

Each folder in `skills/` is self-contained. Copy the ones you want into your agent's skills directory.

## Usage

Ask in plain language:

```
> How AI-ready is this repo?
> Assess our team's AI readiness
> Where do I sit on the AI readiness matrix?
```

## How the three fit together

The skills share one checklist, split by who can answer it:

| Sections | Topic | Skill |
|----------|-------|-------|
| 1–3 | Documentation, agentic repo setup, AI-ready SDLC | `assess-project` |
| 4–6 | Project management, team culture, continuous learning | `assess-organization` |
| 7 | Individual readiness | `assess-yourself` |

Project and organization use the same 0–5 scale. The personal assessment uses a matrix instead, because how much you can safely delegate depends on how well you can judge the output.

## Where results go

Results are saved as Markdown files by default. If your agent has a knowledge base connector, such as Notion, the organization and personal skills can save there instead. Results can contain sensitive details about people and projects, so check them before sharing.

## Contributing

1. Edit or add a skill under `skills/<name>/SKILL.md`, with supporting files in `references/`.
2. Keep skills independent of any one company or tool. Don't include client names, internal links, or real assessment results.
3. Run `claude plugin validate .` before opening a pull request.

## License

MIT — see [LICENSE](LICENSE).
