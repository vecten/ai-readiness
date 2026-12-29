"""The organization and personal rubrics use the same levels and gate as assess-project."""

import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import pytest
from readiness.model import Level
from readiness.scoring import PASS_THRESHOLD

SKILLS_DIR = Path(__file__).resolve().parents[1]
LEVEL_HEADING = re.compile(r"^## Level (\d): (\w+)$")
CRITERION_ROW = re.compile(r"^\| `([a-z0-9_]+)` \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$")


@dataclass(frozen=True, slots=True)
class RubricShape:
    skill: str
    criteria_per_level: int
    pillars: frozenset[str]


@dataclass(frozen=True, slots=True)
class CriterionRow:
    id: str
    level: int
    pillar: str


SHAPES = (
    RubricShape(
        "assess-organization",
        5,
        frozenset({"Project management", "Team culture", "Learning"}),
    ),
    RubricShape("assess-yourself", 6, frozenset({"Engineering", "Delegation"})),
)
RUBRICS = pytest.mark.parametrize("shape", SHAPES, ids=lambda shape: shape.skill)


def rubric_text(shape: RubricShape) -> str:
    path = SKILLS_DIR / shape.skill / "references" / "criteria.md"
    return path.read_text(encoding="utf-8")


def level_names(text: str) -> dict[int, str]:
    matches = (LEVEL_HEADING.match(line) for line in text.splitlines())
    return {int(match[1]): match[2] for match in matches if match}


def criterion_rows(text: str) -> list[CriterionRow]:
    rows: list[CriterionRow] = []
    level = 0
    for line in text.splitlines():
        if heading := LEVEL_HEADING.match(line):
            level = int(heading[1])
        elif row := CRITERION_ROW.match(line):
            rows.append(CriterionRow(id=row[1], level=level, pillar=row[2].strip()))
    return rows


@RUBRICS
def test_levels_are_the_ones_assess_project_uses(shape: RubricShape) -> None:
    expected = {int(level): level.name.capitalize() for level in Level}
    assert level_names(rubric_text(shape)) == expected


@RUBRICS
def test_every_level_has_the_same_number_of_criteria(shape: RubricShape) -> None:
    counts = Counter(row.level for row in criterion_rows(rubric_text(shape)))
    assert counts == {int(level): shape.criteria_per_level for level in Level}


@RUBRICS
def test_criterion_ids_are_unique_and_pillars_known(shape: RubricShape) -> None:
    rows = criterion_rows(rubric_text(shape))
    assert len({row.id for row in rows}) == len(rows)
    assert {row.pillar for row in rows} == shape.pillars


@RUBRICS
def test_the_stated_gate_is_the_one_assess_project_applies(shape: RubricShape) -> None:
    assert f"at least {PASS_THRESHOLD:.0%} of" in rubric_text(shape)


def test_engineering_and_delegation_carry_equal_weight_at_every_level() -> None:
    [personal] = [shape for shape in SHAPES if shape.skill == "assess-yourself"]
    counts = Counter((row.level, row.pillar) for row in criterion_rows(rubric_text(personal)))
    assert set(counts.values()) == {personal.criteria_per_level // 2}
