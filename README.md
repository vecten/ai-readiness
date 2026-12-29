# AI Readiness

Agent skills that assess how ready you are to work with AI agents, at three levels: a project, an organization, and yourself. Each one places you on the same five-level scale and shows what blocks the next level. For projects, a set of `fix-*` skills then closes the gaps.

## The scale

| Level | Name | Project | Organization | Yourself |
|-------|------|---------|--------------|----------|
| 1 | Functional | It builds, and has tests and linting | Work is written down, and people have started using AI | You deliver defined work with AI as a helper |
| 2 | Documented | Agents can find the setup, commands and rules | The way of working is written down | You own features and give agents scoped tasks |
| 3 | Standardized | Security, observability and releases are in place | AI is the team's normal way of working | You design systems and write specs agents implement |
| 4 | Optimized | Feedback is fast and measured | Coordination is automated and measured | You raise the quality of other people's and agents' work |
| 5 | Autonomous | Agents work in the repository's own loop | Agents keep information current; people approve | You set direction for teams and for agents that run on their own |

Everyone starts at Level 1. Passing 80% of a level's criteria unlocks the next. The level names, the 80% rule and the project pillars are modelled on [Factory's Agent Readiness](https://docs.factory.com/agent-readiness/overview). The criteria are our own, so a result here is not a Factory score.

## Skills

### Assess

| Skill | Assesses | Who it's for | Result |
|-------|----------|--------------|--------|
| `assess-project` | A code repository, against criteria in nine pillars | Engineers | Level, evidence per criterion, and comparison with an earlier report |
| `assess-organization` | A team's project management, culture, and learning practices | Team leads, managers | Level, blocking gaps and three actions |
| `assess-yourself` | Your engineering judgement and how much you delegate to agents | Anyone writing software | Level, whether the two are in balance, and one next step |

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
> What's my AI readiness level?
```

## How the three fit together

The level names and the 80% rule are the same everywhere, but the criteria are different, so compare a result with its own earlier results rather than across skills.

The personal assessment adds a balance check. How much you can safely delegate depends on how well you can judge the output, so it scores the two separately and tells you when one runs ahead of the other.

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
