# AI Readiness

Agent skills that assess how ready you are to work with AI agents, at three levels: a project, an organization, and yourself. Each one ends with concrete next steps, not just a score. For projects, a set of `fix-*` skills then closes the gaps.

## The project scale

| Level | Name | Project |
|-------|------|---------|
| 1 | Functional | It builds, and has tests and linting |
| 2 | Documented | Agents can find the setup, commands and rules |
| 3 | Standardized | Security, observability and releases are in place |
| 4 | Optimized | Feedback is fast and measured |
| 5 | Autonomous | Agents work in the repository's own loop |

Every repository starts at Level 1. Passing 80% of a level's criteria unlocks the next. The level names, the 80% rule and the project pillars are modelled on [Factory's Agent Readiness](https://docs.factory.com/agent-readiness/overview). The criteria are our own, so a result here is not a Factory score.

## Skills

### Assess

| Skill | Assesses | Who it's for | Result |
|-------|----------|--------------|--------|
| `assess-project` | A code repository, against criteria in nine pillars | Engineers | Level, evidence per criterion, and comparison with an earlier report |
| `assess-organization` | A team's project management, culture, and learning practices | Team leads, managers | Scorecard (0–5) with quick wins |
| `assess-yourself` | Your engineering skill and how much you delegate to agents | Anyone writing software | Position on a Skill × Agentic matrix, with one next step |

### Fix a project's gaps

`fix-readiness` turns an `assess-project` report into an ordered plan and runs the skills below. You can also use each one on its own. They work on a separate branch and push only with your approval.

| Skill | Covers |
|-------|--------|
| `fix-build-setup` | Lockfiles, runtime versions, one task runner, documented build and test commands |
| `fix-code-quality` | Linter, formatter, type checker, pre-commit hooks |
| `fix-test-suite` | Unit and integration tests, coverage threshold, flaky tests |
| `fix-agent-docs` | README, AGENTS.md, contributing guide, architecture docs |
| `fix-dev-environment` | Dev container, environment variable template, local services |
| `fix-ci-pipeline` | Pull request checks, fast feedback, automated releases |
| `fix-repo-governance` | Branch rules, CODEOWNERS, templates, labels |
| `fix-supply-chain-security` | Secret, dependency and static security scanning, dependency updates |
| `fix-agent-security` | Agent permissions and credentials, prompt injection, AI threat model |
| `fix-observability` | Structured logging, tracing, metrics, error tracking |
| `fix-product-experimentation` | Product analytics and feature flags |
| `fix-agent-automation` | Skills for recurring work, agents in CI, feedback loops |

## Installation

### Claude Code

```
/plugin marketplace add vecten/ai-readiness
/plugin install ai-readiness@vecten-ai-readiness
```

### Other agents

`assess-organization` and `assess-yourself` are self-contained: copy their folders into your agent's skills directory. `assess-project` and the `fix-*` skills share scripts and files in `references/`, so keep the whole repository together when you use them.

### Requirements

`assess-project` and the `fix-*` skills need Git and Python 3.13 or later (or [uv](https://docs.astral.sh/uv/)). To read hosting settings such as branch protection, they use `gh` for GitHub or `glab` for GitLab.

## Usage

Ask in plain language:

```
> How AI-ready is this repo?
> Fix the readiness gaps
> Assess our team's AI readiness
> Where do I sit on the AI readiness matrix?
```

## How the three fit together

`assess-project` places a repository on the five levels above. `assess-organization` scores its checklist 0–5. `assess-yourself` uses a matrix, because how much you can safely delegate depends on how well you can judge the output. Compare a result with its own earlier results rather than across skills.

Teams can add, change or disable project criteria in a `.readiness/criteria.toml` file; see `references/readiness-extension-example.toml`.

## Where results go

`assess-project` writes its reports to a temporary directory unless you ask for them in the repository. The other results are saved as Markdown files by default. If your agent has a knowledge base connector, such as Notion, the organization and personal skills can save there instead. Results can contain sensitive details about people and projects, so check them before sharing.

## Contributing

1. Edit or add a skill under `skills/<name>/SKILL.md`, with supporting files in `references/`.
2. Keep skills independent of any one company or tool. Don't include client names, internal links, or real assessment results.
3. When you change what a project criterion checks, bump `version` in `skills/assess-project/criteria.toml` so that reports stay comparable.
4. Run `make preflight` (lint, types, tests, workflow lint and a secret scan; needs uv and gitleaks) and `claude plugin validate .` before opening a pull request.

The cases in `skills/*/evals/` call a model and cost money, so they are run by hand. `make test` only checks their structure.

## License

MIT — see [LICENSE](LICENSE).
