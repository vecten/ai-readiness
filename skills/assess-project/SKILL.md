---
name: assess-project
description: >
  Audit a code repository against the AI readiness checklist,
  then interactively improve it. Use this skill whenever the user asks to
  audit, assess, evaluate, or improve a codebase for AI readiness, agentic
  workflows, or AI enablement. Also trigger when the user mentions
  "AI checklist", "AGENTS.md", "AI-ready repo", "agentic setup",
  "repo audit", or wants to prepare a project for AI agents like
  Claude Code or Cursor. Even if the user just says "make this repo
  AI-ready" or "check how well our project supports AI tools", this skill
  applies. Covers documentation readiness, agentic repo setup
  (AGENTS.md, skills, sub-agents), and AI-ready SDLC (engineering
  foundations, observability, infrastructure, security, AI-specific policies).
---

# AI Repository Audit & Improvement

This skill guides you through a two-phase workflow:

1. **Audit** — Systematically examine a code repository against the AI readiness checklist (sections 1–3), scoring each item 0–5 with evidence.
2. **Improve** — Work interactively with the user to close the gaps found in the audit, generating files, configs, and documentation.

## Before you start

Read these reference files to understand the scoring criteria and the research behind them:

1. `references/checklist.md` — The audit checklist with scoring criteria
2. `references/research-findings.md` — Key findings from the ETH Zurich study on AGENTS.md effectiveness

Paths are relative to this SKILL.md.

The research findings are important context: they show that AGENTS.md files do not generally improve agent performance, while increasing costs by over 20%. The improvement phase of this skill is designed with these findings in mind — we generate minimal, non-redundant context files.

---

## Phase 1: Audit

The audit is a structured sweep of the repository. Work through it methodically — don't skip ahead or guess. The goal is an honest, evidence-based snapshot.

### Step 1: Orient yourself

Before scoring anything, understand the project:

1. Read the root directory listing (files and top-level folders)
2. Read `README.md` (or equivalent) if it exists
3. Read `AGENTS.md` if it exists
4. Identify the tech stack, language(s), and framework(s)
5. Check for a `docs/` directory, ADRs, or similar documentation folders
6. Check for CI/CD configs (`.github/workflows/`, `.gitlab-ci.yml`, `Jenkinsfile`, etc.)
7. Check for test directories and test configuration (`pytest.ini`, `jest.config`, `.rspec`, etc.)
8. Check for linting/formatting configs (`.eslintrc`, `.flake8`, `pyproject.toml [tool.ruff]`, `.pre-commit-config.yaml`, etc.)
9. Check for security tooling configs (`.snyk`, `trivy.yaml`, Dependabot, etc.)
10. Check for agent skill definitions or sub-agent configs (`.claude/`, `.cursor/`, MCP configs, etc.)
11. Check for a task runner (`Makefile`, `justfile`, `taskfile.yml`) and if present, read its targets
12. Check for local dev setup scripts (`make setup`, `docker-compose.yml`, `setup.sh`, `Vagrantfile`, etc.)
13. Check for observability configs (Sentry DSN, error tracking SDK init, APM integration, alerting rules)
14. Check for Infrastructure as Code (`terraform/`, `infra/`, `pulumi/`, `cdk/`, Helm charts, ArgoCD configs)
15. Check for deployment pipeline configs beyond CI (deploy scripts, release workflows, staging/production manifests)

Take notes as you go. You'll need specific file paths and content excerpts as evidence.

### Step 2: Score each checklist item

Go through every item in `references/checklist.md` and assign a score from 0 to 5. For each item, record:

- **Score** (0–5)
- **Evidence** — What you found (or didn't find) that justifies the score. Be specific: file paths, line numbers, content snippets. A score without evidence is worthless.
- **Quick win** (optional) — If the score is below 4 and there's an obvious, low-effort improvement, note it.

Important scoring principles:

- Be honest. Inflated scores waste everyone's time. If something is partially done, give it a 2 or 3, not a 4.
- Score what exists in the repo, not what might exist elsewhere. If docs are "probably in Confluence somewhere", that's a 1, not a 3.
- An empty or boilerplate file scores lower than no file at all with a clear note in the README about where the info lives.
- For items about processes (e.g., "AI-generated code goes through human review"), look for evidence in CI configs, PR templates, CODEOWNERS, branch protection rules, or documented policies. If you can't find evidence, score conservatively and note what you looked for.
- **Quality over quantity for AGENTS.md (items 2.1–2.5):** Research shows context files generally don't improve agent success rates, but raise cost by over 20%, so every line should earn its place. A bloated AGENTS.md that duplicates README content and lists obvious directory structures should score *lower* than a concise one covering only non-discoverable information. See `references/research-findings.md` and the quality note in `references/checklist.md`.

### Step 3: Generate the audit report

Create the report as `AI_AUDIT_REPORT.md` in the repository root. Use this structure:

```markdown
# AI Enablement Audit Report

**Repository**: [repo name]
**Date**: [date]
**Auditor**: Claude (AI-assisted audit)
**Checklist version**: AI Readiness Checklist v1.1 — Sections 1–3

## Summary

| Section | Avg Score | Items Assessed |
|---------|-----------|----------------|
| 1. Documentation Readiness | X.X / 5 | 7 |
| 2. Agentic Code Repository Setup | X.X / 5 | 14 |
| 3. AI-Ready SDLC | X.X / 5 | 36 |
| — 3.1 Engineering Foundations | X.X / 5 | 28 |
| — 3.2 AI-Specific SDLC Policies | X.X / 5 | 3 |
| — 3.3 Security (AI-Specific) | X.X / 5 | 5 |
| **Overall** | **X.X / 5** | **57** |

## Score Distribution

🟢 Fully implemented (5): X items
🟡 Well implemented (4): X items
🟠 Partially implemented (2-3): X items
🔴 Missing or minimal (0-1): X items

## Top 5 Quick Wins

[List the 5 highest-impact, lowest-effort improvements found during the audit]

---

## 1. Documentation Readiness (X.X / 5)

### 1.1 Consistent documentation structure — Score: X/5
**Evidence**: [what you found]
**Quick win**: [if applicable]

[... repeat for each item ...]

---

## 2. Agentic Code Repository Setup (X.X / 5)

[... all items ...]

---

## 3. AI-Ready SDLC (X.X / 5)

### 3.1 Engineering Foundations (X.X / 5)

#### Local Development Environment
[... items 3.1–3.2 ...]

#### Code Quality Automation
[... items 3.3–3.6 ...]

#### Testing
[... items 3.7–3.13 ...]

#### Security Scanning
[... items 3.14–3.18 ...]

#### Observability
[... items 3.19–3.22 ...]

#### Infrastructure & Deployment
[... items 3.23–3.28 ...]

### 3.2 AI-Specific SDLC Policies (X.X / 5)
[... items 3.29–3.31 ...]

### 3.3 Security — AI-Specific (X.X / 5)
[... items 3.32–3.36 ...]

---

## Recommended Improvement Plan

### Documentation Redundancy Assessment
[If AGENTS.md exists, note what percentage of its content duplicates README or other discoverable files.
If no AGENTS.md exists, note what information from existing docs would NOT need to be repeated in one.]

### High Priority (score 0–1)
[List items and recommended actions]

### Medium Priority (score 2–3)
[List items and recommended actions]

### Low Priority (score 4 — polish)
[List items and recommended actions]
```

Present the report to the user. Give them time to review and ask questions before moving to Phase 2.

---

## Phase 2: Improve

After the audit, shift to interactive improvement. The user drives priorities — don't assume they want to fix everything at once.

### How to approach improvements

1. **Run a documentation redundancy check first.** Before generating any new files, catalog what already exists: README content, CI configs, linter configs, package manager files, existing docs/. This prevents creating files that duplicate existing information — duplicates add cost, drift out of date, and give the agent nothing it couldn't already find.

2. **Start with the quick wins from the audit.** Present the top 5 and ask which ones they'd like to tackle first.

3. **Work one item at a time.** For each improvement:
   - Explain what you're going to create or change and why
   - Generate the content (file, config, documentation section)
   - Show it to the user for review
   - Apply it after they approve
   - Update the relevant score in your mental model

4. **Generate, don't just advise.** The value of this skill is in producing actual artifacts. If the repo needs an AGENTS.md, write the whole thing — don't just say "you should create an AGENTS.md." If CI needs a security scanning step, write the workflow YAML.

### Common improvements and how to approach them

#### AGENTS.md (items 2.1–2.5)

Keep this file short. Research shows context files generally don't improve success rates and add cost (see `references/research-findings.md`), so its value is in telling the agent things it would otherwise get wrong. The principle is: **include only what the agent cannot discover from existing files.**

Before writing AGENTS.md, do a **documentation redundancy check**:

1. List what's already documented in README.md, pyproject.toml/package.json, CI configs, and docs/
2. For each piece of information you'd normally put in AGENTS.md, check: "Is this already discoverable?"
3. Only include information that fails the discoverability test

A good AGENTS.md should be **short** (under 200 lines is ideal, over 500 is a red flag) and contain:

- **Exact setup commands** — How to install deps and run the app, but only if these aren't obvious from README or standard tooling. If `pip install -e .` works, don't say it. If the project requires `uv sync && uv run migrate`, say that.
- **Exact test commands** — How to run the full test suite and any subsets. This is the single most valuable thing to include, because wrong test commands cause silent failures.
- **Required tooling** — If the project uses `uv` not `pip`, `ruff` not `flake8`, `pnpm` not `npm`, say so explicitly. Agents reliably follow these directives.
- **Danger zones** — Code areas that are fragile, legacy, off-limits, or require extra caution. E.g., "Don't modify `auth/legacy.py` — it's being replaced in Q2" or "The migration system is order-sensitive; never reorder migration files."
- **Non-obvious constraints** — Things the agent would get wrong without being told, that can't be inferred from the code. E.g., "This project supports Python 3.9+; don't use walrus operators" or "All API responses must include pagination headers."

A good AGENTS.md should **not** contain:

- Repository overviews or directory listings (agents can `ls` and `find`)
- Information already in README.md (don't duplicate)
- Lengthy coding style guides (linters enforce this; just point to the linter config)
- Descriptions of what modules do (agents can read the code)
- General best practices the agent already knows ("write clean code", "add tests")
- Commit message formats (unless truly unusual)

**The minimalism test**: For each line you'd add, ask: "Would the agent get this wrong without being told?" If no — leave it out. Every unnecessary instruction is a cost with no clear benefit.

When building AGENTS.md from the actual codebase, read these files to extract the non-obvious parts:
- `Makefile` / `justfile` / `taskfile.yml` for project-specific commands
- CI configs for the canonical test/lint/build commands
- `.pre-commit-config.yaml` for enforced quality tooling
- `pyproject.toml` / `package.json` for tooling choices
- Any `CONTRIBUTING.md` for non-obvious process requirements

If a Makefile already exists, AGENTS.md can be even shorter — just say "use `make <target>` for all common operations" and point to `make help`.

#### Makefile / Task Runner (items 2.6a–2.6c)

If the repo has no Makefile (or equivalent like `justfile` or `taskfile.yml`), suggest creating one. This is often the single highest-ROI improvement for agent usability — it gives every agent a consistent, discoverable interface to the project's toolchain regardless of language or framework.

Generate a `Makefile` by inspecting the actual project setup. Read `pyproject.toml`, `package.json`, CI configs, and existing scripts to find the real commands, then wrap them in make targets.

Use this structure as a starting point, adapting to the actual stack:

```makefile
.DEFAULT_GOAL := help

.PHONY: help install test lint format run clean typecheck

help: ## Show this help message
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install dependencies
	# e.g., uv sync, pip install -e ".[dev]", npm install

test: ## Run test suite
	# e.g., pytest, npm test, cargo test

test-unit: ## Run unit tests only
	# e.g., pytest tests/unit

test-integration: ## Run integration tests
	# e.g., pytest tests/integration

lint: ## Run linters
	# e.g., ruff check ., eslint .

format: ## Auto-format code
	# e.g., ruff format ., prettier --write .

typecheck: ## Run type checker
	# e.g., mypy src/, tsc --noEmit

run: ## Start the application
	# e.g., uvicorn app:main, npm start

clean: ## Remove build artifacts
	# e.g., rm -rf dist/ .pytest_cache/ __pycache__/

ci: lint typecheck test ## Run the full CI check locally
```

Key principles when generating the Makefile:

- **Use the project's actual commands.** Don't guess — read CI configs and package manifests to find the canonical commands.
- **`make help` is mandatory.** The self-documenting `## comment` pattern lets agents (and humans) run `make help` to discover available targets.
- **Include a `ci` target** that runs the same checks as CI. This is extremely valuable for agents — they can run `make ci` before submitting a PR to catch issues locally.
- **Keep it simple.** A Makefile that wraps complex commands is useful. A Makefile with complex make logic is not. Use `.PHONY` for everything, avoid conditionals unless necessary.
- **Pair it with AGENTS.md.** Once the Makefile exists, AGENTS.md can say: "Run `make help` to see all available commands. Always run `make ci` before submitting changes." That's potentially the entire AGENTS.md testing section.

#### README improvements (items 1.3, 1.6)

If the README is thin, enhance it. But keep in mind the redundancy principle — README is the primary documentation file, and AGENTS.md should only supplement it with agent-specific details. A good README for AI readiness should have:
- Project description and purpose
- Setup instructions (prerequisites, install, run)
- Architecture overview or link to docs
- Contributing guidelines or link to AGENTS.md
- Links to further documentation

If the README is already comprehensive, the AGENTS.md can be very short — just test commands, required tooling, and danger zones.

#### Local Development Environment (items 3.1–3.2)

If the repo lacks a reproducible setup path:
- Create or improve a setup script (`make setup`, `docker-compose.yml`, or equivalent)
- Ensure `README.md` documents the clone-to-running path
- Remove dependencies on shared remote resources where possible (e.g., use local DB via Docker instead of shared staging DB)

The goal: a new developer or agent should go from `git clone` to a running app in under 15 minutes.

#### Code Quality Automation (items 3.3–3.6)

If linting, formatting, or type checking is missing or unenforced:
- Add linter config (e.g., `ruff.toml`, `.eslintrc`)
- Add formatter config (e.g., Ruff format, Prettier)
- Add type checker config (e.g., `mypy.ini`, `tsconfig.json` strict mode)
- Generate a `.pre-commit-config.yaml` to enforce all three locally before code reaches CI

#### Testing improvements (items 3.7–3.13)

If test coverage is low or test infrastructure is missing:
- Add test configuration files
- Create example test files that demonstrate the expected patterns for unit, integration, and e2e tests
- Add coverage configuration and thresholds
- Ensure tests can be run locally with a single command (`make test`)

#### CI/CD & Infrastructure improvements (items 3.14–3.18, 3.23–3.28)

Look at the existing CI config and suggest additions:
- SAST scanning (Semgrep, CodeQL, Bandit)
- Dependency scanning (pip-audit, npm audit, Trivy)
- Container image scanning if applicable
- IaC scanning if applicable (Checkov, tfsec)
- Coverage reporting and thresholds
- PR template with review checklist
- Deployment pipelines for staging and production
- CI/CD cycle time tracking

Generate the actual workflow files or config additions.

#### Observability (items 3.19–3.22)

If error tracking or monitoring is missing:
- Suggest error tracking integration (Sentry, Bugsnag) with a concrete setup snippet
- Recommend APM for production environments
- Suggest alerting rules for error rate spikes and performance degradation
- Note: these often require organizational decisions (tool selection, budget) — flag what can be done in-repo vs. what needs team discussion

#### Documentation structure (items 1.1, 1.4, 1.5)

If docs are scattered or missing:
- Create a `docs/` directory structure
- Generate ADR templates with the first ADR (ADR-001: initial architecture)
- Create SOP templates for critical workflows

### After each improvement

After generating and applying improvements, offer to re-score the affected items so the user can see progress. Keep a running tally of the overall score improvement.

### Wrapping up

When the user is satisfied (or wants to stop), offer to update the `AI_AUDIT_REPORT.md` with the new scores and a changelog of what was improved in this session.

---

## Tone and approach

- Be direct and specific. "Your README is missing setup instructions" is better than "Consider enhancing your documentation."
- Cite file paths and line numbers when discussing issues.
- When generating files, match the existing repo's style and conventions (e.g., if they use tabs, use tabs; if they write in British English, follow suit).
- Don't overwhelm the user. After presenting the audit, let them pick what to work on. Some teams have constraints you can't see from the code alone.
- If something scores 0 and would require major organizational change (not just a file), say so — not everything can be fixed in one session.
