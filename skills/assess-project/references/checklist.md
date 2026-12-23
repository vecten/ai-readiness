# AI Readiness Checklist — Sections 1–3 (Project)

> Each item is rated 0–5 where 0 = "doesn't exist at all" and 5 = "fully implemented in all aspects".

---

## 1. Documentation Readiness

Documentation is structured for both human readers and AI agents, enabling seamless consumption by both.

| ID    | Item |
|-------|------|
| 1.1   | All project documentation follows a consistent structure with clear headings, metadata, and context |
| 1.2   | Documents include machine-readable layers (structured metadata, consistent naming, explicit context) alongside human-friendly shorter documents |
| 1.3   | READMEs are comprehensive and self-contained — an agent can orient itself from the README alone |
| 1.4   | Architecture decision records (ADRs) are maintained and up to date |
| 1.5   | Standard operating procedures (SOPs) exist for critical workflows and are written in step-by-step, unambiguous language |
| 1.6   | Documentation is centralized and discoverable (not scattered across Slack threads, personal notes, or tribal knowledge) — ideally a shared knowledge base or .md files in code repositories |
| 1.7   | Key context is never only verbal — anything an agent would need to know is written down |

---

## 2. Agentic Code Repository Setup

Every code repository is configured so AI agents can understand, navigate, and contribute to the codebase effectively.

### AGENTS.md

| ID    | Item |
|-------|------|
| 2.1   | Each repo has an `AGENTS.md` at the root describing the project purpose, structure, conventions, and agent-specific instructions |
| 2.2   | `AGENTS.md` includes guidance on coding style, commit conventions, and PR expectations |
| 2.3   | `AGENTS.md` includes or refers to project architecture and tech stack (points also to ADRs & SOPs) |
| 2.4   | `AGENTS.md` references key entry points, critical modules, and areas requiring extra caution |
| 2.5   | `AGENTS.md` includes instructions how to start the application and run tests |

> **Quality note (items 2.1–2.5):** Research shows that verbose, LLM-generated AGENTS.md files
> do not generally improve agent performance and increase costs by 20%+ (see `research-findings.md`).
> A good AGENTS.md is **minimal and non-redundant** — it contains only information an agent
> cannot discover from existing files. When scoring these items, apply a quality penalty:
>
> - **Score 5** requires the file to be both *complete on essentials* and *concise* — no redundancy with README, no verbose overviews of things the agent can `ls` or `grep` for itself.
> - **Score 4** if the file covers the right topics but is overly verbose or duplicates existing docs.
> - **Score 3** if the file exists and is useful but bloated with unnecessary instructions.
> - A repo with no AGENTS.md but excellent README + CI + docs may score higher overall than one with a bloated AGENTS.md that adds cost without adding information.

### Task Runner (Makefile / justfile / taskfile)

| ID    | Item |
|-------|------|
| 2.6a  | A `Makefile` (or equivalent like `justfile`, `taskfile.yml`) exists at the repo root with common development commands |
| 2.6b  | The task runner covers at minimum: install/setup, test, lint, format, and run/serve |
| 2.6c  | Commands are self-documenting (e.g., `make help` lists available targets with descriptions) |

> **Why this matters for agents:** Research shows agents reliably follow explicit tooling directives.
> A Makefile gives agents a single, discoverable entry point for all common operations — no guessing
> whether it's `pytest`, `python -m pytest`, `uv run pytest`, or `tox`. This is especially effective
> because `make <target>` is consistent across every project, reducing the agent's need to understand
> project-specific toolchain choices. AGENTS.md can then simply say "use `make`" instead of
> documenting every command individually.

### Skills

| ID    | Item |
|-------|------|
| 2.7   | Reusable agent skills are defined and documented (e.g., code generation patterns, review checklists, testing strategies) |
| 2.8   | Skills are version-controlled and shared across relevant repositories |
| 2.9   | Skill definitions include clear input/output contracts and example usage |

### Sub-agents

| ID    | Item |
|-------|------|
| 2.10  | Sub-agent configurations exist for specialized tasks (e.g., code review agent, test generation agent, documentation agent) |
| 2.11  | Sub-agents have scoped permissions and clearly defined responsibilities |
| 2.12  | Orchestration between sub-agents is documented and testable |

---

## 3. AI-Ready SDLC

The software development lifecycle has the guardrails, test coverage, and security posture needed to safely leverage AI at every stage.

### 3.1 Engineering Foundations

*These practices form the safety net that allows AI agents to move fast without breaking things. For production systems, these are prerequisites — not nice-to-haves. For prototypes, assess proportionally.*

#### Local Development Environment

| ID    | Item |
|-------|------|
| 3.1   | Local environment is reproducible from a single command or short setup script (e.g., `make setup`, docker-compose, venv + requirements, npm install) — a new developer or agent should go from clone to running in under 15 minutes |
| 3.2   | Local development doesn't depend on shared remote resources that can break or conflict |

#### Code Quality Automation

| ID    | Item |
|-------|------|
| 3.3   | Linting is configured and enforced (e.g., Ruff, ESLint) |
| 3.4   | Type checking is configured and enforced (e.g., mypy/pyright for Python, TypeScript strict mode) |
| 3.5   | Automated code formatting is configured (e.g., Ruff format, Prettier) — no style debates in reviews |
| 3.6   | Pre-commit hooks enforce linting, formatting, and type checks locally before code reaches CI (e.g., pre-commit framework, Husky) |

#### Testing

| ID    | Item |
|-------|------|
| 3.7   | Unit tests exist for core business logic and utilities |
| 3.8   | Integration tests cover critical service boundaries (DB, APIs, external services) |
| 3.9   | End-to-end tests cover key user flows (where applicable) |
| 3.10  | Smoke tests validate basic system health after deployment |
| 3.11  | Tests can be run locally with a single command |
| 3.12  | Test coverage is measured and visible (e.g., coverage reports in CI) |
| 3.13  | Test coverage thresholds are defined and enforced (merges blocked below threshold) |

#### Security Scanning

| ID    | Item |
|-------|------|
| 3.14  | SAST (Static Application Security Testing) runs in CI (e.g., Bandit for Python, Semgrep, CodeQL) |
| 3.15  | SCA (Software Composition Analysis) checks dependencies for known vulnerabilities (e.g., pip-audit, npm audit, Trivy, Grype) |
| 3.16  | Container image scanning is configured if using containers (e.g., Trivy, Grype) |
| 3.17  | IaC scanning is configured if using Infrastructure as Code (e.g., Checkov, tfsec, KICS) |
| 3.18  | Critical/high findings block merges |

#### Observability

| ID    | Item |
|-------|------|
| 3.19  | Error tracking is configured (e.g., Sentry, Bugsnag) |
| 3.20  | Error tracking is actively monitored and triaged (not just collecting dust) |
| 3.21  | Application Performance Monitoring (APM) is in place for production (e.g., Sentry Performance, Datadog) |
| 3.22  | Alerts exist for error rate spikes and performance degradation |

#### Infrastructure & Deployment

| ID    | Item |
|-------|------|
| 3.23  | Remote environments (staging, production) are managed via Infrastructure as Code (e.g., Terraform, Pulumi, CDK) |
| 3.24  | CI/CD pipelines run quality checks (lint, types, tests) on every PR |
| 3.25  | CI/CD pipelines run security scans (SAST, SCA) on every PR |
| 3.26  | Automated deployment pipeline exists for staging |
| 3.27  | Automated deployment pipeline exists for production |
| 3.28  | CI/CD check + build + deploy cycle times are tracked and optimized: \< 3 min — excellent (tight feedback loop for agents and humans); 3–5 min — good; 5–10 min — acceptable but worth optimizing; \> 10 min — actively harms iteration speed, especially for agentic workflows |

### 3.2 AI-Specific SDLC Policies

*How AI-generated code is treated within the development lifecycle.*

| ID    | Item |
|-------|------|
| 3.29  | AI-generated PRs without sufficient test coverage are blocked or flagged in CI (e.g., coverage diff check) |
| 3.30  | All AI-generated PRs go through human review (or an AI review agent with human escalation) |
| 3.31  | AI agents run lint, types, tests, and security checks locally against all changes before submitting PRs |

### 3.3 Security (AI-Specific)

*Security considerations for AI agent integration.*

| ID    | Item |
|-------|------|
| 3.32  | AI agents run with least-privilege access — limited file system access, no secrets in prompts |
| 3.33  | Prompt injection risks are assessed for any AI-facing interfaces |
| 3.34  | AI-generated code goes through the same security review as human-written code |
| 3.35  | No credentials in repos, agent configs, or prompt context (not even `.env` files — AI agents can access them). Use secret managers instead (e.g., 1Password `op` CLI) |
| 3.36  | An AI-specific threat model or risk assessment exists and is reviewed periodically |

---

## Scoring Guide

| Score | Meaning |
|-------|---------|
| 0     | Doesn't exist at all |
| 1     | Awareness only — discussed but not started |
| 2     | Partially started — some ad hoc effort, not systematic |
| 3     | Implemented for key areas but inconsistent or incomplete |
| 4     | Well implemented across most of the project with minor gaps |
| 5     | Fully implemented in all aspects, maintained, and reviewed regularly |

## Evidence Expectations

When scoring, the auditor should cite specific evidence for each rating:

- **Score 0**: Confirm absence (e.g., "no AGENTS.md found", "no test directory exists")
- **Score 1–2**: Note what partial artifacts exist (e.g., "README exists but has no setup instructions")
- **Score 3–4**: Describe what's present and what's missing (e.g., "CI runs unit tests but no integration or e2e tests")
- **Score 5**: Confirm completeness with specifics (e.g., "AGENTS.md covers purpose, structure, style, tests, and architecture with links to ADRs")
