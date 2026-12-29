"""AI security criteria: what the scanner proves and what it leaves to a judgement."""

from datetime import UTC, datetime
from pathlib import Path

import pytest
from fakes import InMemoryRepoFiles, hosting_facts
from readiness.evaluate import evaluate
from readiness.model import NO_JUDGEMENTS, ROOT_APP, AppResult, Level, Outcome, Pillar
from readiness.rubric import load_rubric

RUBRIC = load_rubric((Path(__file__).resolve().parents[1] / "criteria.toml").read_text("utf-8"))
LEVEL_BY_CRITERION = {
    "agent_permissions": Level.STANDARDIZED,
    "agent_credentials": Level.STANDARDIZED,
    "prompt_injection": Level.OPTIMIZED,
    "ai_threat_model": Level.OPTIMIZED,
}
# Assembled here so that secret scanners don't flag this file.
FAKE_TOKENS = (
    "sk-" + "ant-" + "a" * 24,
    "gh" + "p_" + "a" * 36,
    "github" + "_pat_" + "a" * 24,
    "gl" + "pat-" + "a" * 20,
    "xox" + "b-" + "1" * 12,
    "AK" + "IA" + "A" * 16,
)


def result(criterion_id: str, files: dict[str, str]) -> AppResult:
    results = evaluate(
        RUBRIC,
        InMemoryRepoFiles(files),
        apps=(ROOT_APP,),
        facts=hosting_facts(),
        judgements=NO_JUDGEMENTS,
        now=datetime(2026, 12, 29, tzinfo=UTC),
    )
    [match] = [item for item in results if item.criterion.id == criterion_id]
    return match.app_results[0]


def test_ai_security_criteria_sit_in_the_security_pillar_at_their_level() -> None:
    found = {
        str(criterion.id): criterion.level
        for criterion in RUBRIC.criteria
        if criterion.id in LEVEL_BY_CRITERION and criterion.pillar is Pillar.SECURITY
    }
    assert found == LEVEL_BY_CRITERION


@pytest.mark.parametrize("criterion_id", LEVEL_BY_CRITERION)
def test_files_alone_never_pass_an_ai_security_criterion(criterion_id: str) -> None:
    assert result(criterion_id, {"README.md": ""}).outcome is Outcome.NEEDS_REVIEW


@pytest.mark.parametrize("token", FAKE_TOKENS, ids=lambda token: token[:4])
@pytest.mark.parametrize("path", [".mcp.json", ".claude/settings.json", "AGENTS.md"])
def test_a_token_in_an_agent_file_fails_without_repeating_the_token(path: str, token: str) -> None:
    found = result("agent_credentials", {path: f'{{"env": {{"KEY": "{token}"}}}}'})
    assert found.outcome is Outcome.FAIL
    assert path in found.evidence[0]
    assert token not in " ".join(found.evidence)


def test_a_reference_to_a_secret_is_left_to_the_reviewer() -> None:
    found = result("agent_credentials", {".mcp.json": '{"env": {"KEY": "${TICKETS_TOKEN}"}}'})
    assert found.outcome is Outcome.NEEDS_REVIEW


@pytest.mark.parametrize(
    ("criterion_id", "path", "content"),
    [
        ("agent_permissions", ".claude/settings.json", '{"permissions": {"deny": []}}'),
        ("agent_permissions", ".codex/config.toml", 'sandbox_mode = "read-only"'),
        ("prompt_injection", "src/app.py", "import anthropic\n"),
        ("prompt_injection", "src/app.ts", 'import OpenAI from "openai";\n'),
        ("ai_threat_model", "docs/threat-model.md", "# Threat model\n\nPrompt injection\n"),
    ],
)
def test_the_scanner_points_the_reviewer_at_the_file(
    criterion_id: str, path: str, content: str
) -> None:
    found = result(criterion_id, {path: content})
    assert found.outcome is Outcome.NEEDS_REVIEW
    assert path in found.evidence


def test_model_calls_in_tests_only_are_not_a_lead() -> None:
    found = result("prompt_injection", {"tests/test_app.py": "import anthropic\n"})
    assert "tests/test_app.py" not in found.evidence
