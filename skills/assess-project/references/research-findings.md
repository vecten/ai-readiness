# Research Findings: Context Files for Coding Agents

> Source: "Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?"
> Gloaguen, Mündler, Müller, Raychev, Vechev — ETH Zurich / LogicStar.ai — February 2026
> arXiv:2602.11988 — https://arxiv.org/abs/2602.11988
>
> The figures below come from v1 (February 2026). The abstract of v3 (September 2026) concludes that
> context files, whether LLM-generated or developer-written, do not generally improve success rates while
> raising inference cost by over 20% on average. Treat the small per-type differences below as superseded.

## Key Results

### Performance impact

- **LLM-generated context files reduce task success rates by ~3% on average** across models and benchmarks.
- **Developer-written context files improve success rates by ~4% on average**, but the effect is modest and inconsistent across agents.
- **All context files increase inference cost by 20%+** due to more steps, more tool calls, and more reasoning tokens.

### Behavioral changes

- Agents **do follow instructions** in context files — tool usage increases significantly when tools are mentioned (e.g., `uv` used 1.6×/instance when mentioned vs. <0.01× when not).
- Context files cause agents to **explore more broadly**: more file reads, more grep searches, more tests run, more files written.
- This broader exploration **does not translate into better task resolution** — it creates overhead without improving outcomes.
- Agents with context files spend **22% more reasoning tokens** (measured via GPT-5.2's adaptive reasoning), suggesting the extra instructions make tasks subjectively harder for the agent.

### Why context files often don't help

1. **Repository overviews are ineffective.** Context files don't help agents find relevant files faster (Figure 4 in the paper). The number of steps before first interaction with a relevant file is the same with or without context files.
2. **Redundancy with existing docs.** LLM-generated context files largely duplicate what's already in README, docstrings, and config files. When all other documentation is removed, LLM-generated files actually help (+2.7%).
3. **Unnecessary requirements create obligations.** Style guides, commit conventions, and tool preferences in context files become additional constraints the agent must satisfy, diverting effort from the actual task.

### What works

- **Minimal, human-written requirements** that describe only things the agent can't discover on its own.
- **Specific tooling directives** (e.g., "use `uv` not `pip`", "run tests with `pytest -x`") are followed reliably.
- **Task runners (Makefile, justfile)** give agents a single discoverable interface to project commands, reducing the need for verbose AGENTS.md documentation. A `make help` command eliminates entire sections of context files.
- **Danger zone warnings** about fragile or off-limits code areas.
- Context files are most valuable for **poorly documented repos** where there's no README or docs to rely on.

## Implications for AGENTS.md Authoring

### Do include

- How to install dependencies (exact commands, especially if non-obvious)
- How to run tests (exact commands)
- Tools the agent must use (e.g., `uv`, `ruff`, specific test runners)
- A pointer to the Makefile if one exists (e.g., "run `make help` to see all available commands")
- Genuine danger zones — code areas that are fragile, off-limits, or require extra caution
- Non-obvious architectural constraints that can't be inferred from the code
- Anything that would cause a silent failure if the agent got it wrong

### Do not include

- Repository overviews or directory listings (agents can `ls` and `find` on their own)
- Information already present in README.md, pyproject.toml, package.json, or CI configs
- Lengthy coding style guides (linters enforce this better than prose)
- General best practices the agent already knows (e.g., "write clean code", "add tests")
- Descriptions of what modules do (agents can read the code)

### The minimalism test

Before including something in AGENTS.md, ask: **"Would the agent get this wrong without being told?"** If the answer is no — if the information is discoverable from existing files, inferable from the code, or just standard practice — leave it out. Every unnecessary instruction is a cost with no clear benefit.
