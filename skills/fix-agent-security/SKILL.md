---
name: fix-agent-security
description: >
  Limit what coding agents and AI features can reach or be tricked into:
  least-privilege agent settings, no credentials in agent files, defences
  against prompt injection, and a threat model for AI. Use when a readiness
  report flags agent permissions, agent credentials, prompt injection or AI
  threat model criteria, or the user asks to "lock down agent permissions" or
  "protect our app from prompt injection".
---

# Fix Agent Security

An agent can do whatever its credentials and settings allow, and it reads text that other people wrote. Follow `references/readiness-fix-protocol.md` (this plugin). Scanning code and dependencies belongs to `fix-supply-chain-security`; agents running in CI belong to `fix-agent-automation`.

## Fixes

| Criterion | Mode | Fix |
|---|---|---|
| `agent_permissions` | interactive | Committed settings for each coding agent the repo uses: deny reading secrets, limit writes to the workspace, ask before destructive or outward-facing actions |
| `agent_credentials` | interactive | Environment or secret-manager references in agent settings, MCP configuration and instructions; local secret files ignored by git |
| `prompt_injection` | interactive | Untrusted text kept apart from instructions, tool limits enforced in code, and tests that try an injection |
| `ai_threat_model` | guidance | `docs/ai-threat-model.md`: what agents and AI features can reach, the main risks and controls, an owner and a review date |

## Decisions to ask (interactive)

1. Which coding agents the team uses here, and which actions must always wait for a person (recommended: pushing, deploying, deleting data, changing cloud resources, sending messages).
2. Which secret manager or environment mechanism supplies credentials to agents and MCP servers.
3. For each tool an AI feature can call: the limit that must hold whatever the model says, and which calls need a person's approval.

## Workflow

### Step 1 — Credentials first

Search agent settings, MCP configuration and instruction files, and check that local secret files are ignored by git. Report a committed credential to the user at once, by file and key name and never by value: it needs rotating, because removing it from the file leaves it in git history. Rotation is the user's step. Then replace it with a reference.

Done when: no agent file holds a credential, and the user has the list of credentials to rotate.

### Step 2 — Agent permissions

Write or tighten the settings file of each agent in use, following that agent's current documentation for the exact keys (for Claude Code, `permissions` in `.claude/settings.json`; for Codex, the sandbox and approval settings in `.codex/config.toml`). Replace blanket allow rules with the commands the task runner needs. A rule in AGENTS.md is a request, not a limit, so it doesn't count.

Done when: the agent, started in the worktree, is refused when it tries to read a dummy secret file, and can still run the repository's checks.

### Step 3 — Prompt injection

For each app that calls a model, trace every piece of text that reaches it (user input, documents, web pages, tool results) and every action it can cause. Then:

- Keep instructions fixed, and pass untrusted text as user content or tool results, never inside the system prompt.
- Enforce limits in the code behind each tool: validate arguments, check the end user's own permissions, and ask a person before irreversible actions. Assume that an injection will sometimes succeed, so the damage must be small.
- Treat model output as untrusted wherever it is rendered, executed or used in a query.
- Add offline tests with a fake model client that returns the call an attacker wants, and assert that the code refuses it.

Done when: each tool's limit has a test that fails if the limit is removed.

### Step 4 — Threat model

Draft `docs/ai-threat-model.md` from what Steps 1–3 found: each agent and AI feature, the data and actions it can reach, the main risks with the control for each, and the risks still open. Leave the owner, the accepted risks and the review date for a person to fill in.

Done when: the draft exists and the user knows what a person must decide.

### Step 5 — Verify

Protocol step 6. The scanner always leaves these four to a judgement: cite the settings file, the test or the document that proves each one.
