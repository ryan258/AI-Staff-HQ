"""Tests for capability index tier filtering."""

import pytest
from pathlib import Path

from orchestrator.capability_index import CapabilityIndex


def test_capability_index_defaults_to_active_roster():
    """Capability matching should use the active roster by default."""
    project_root = Path(__file__).resolve().parents[1]
    staff_dir = project_root / "staff"

    index = CapabilityIndex(staff_dir)
    specialists = set(index.list_all_specialists())

    assert "chief-of-staff" in specialists
    assert "copywriter" in specialists
    assert "irony-detector" not in specialists
    assert len(specialists) == 12


def test_capability_index_can_include_experimental_roles():
    """Experimental specialists should be opt-in."""
    project_root = Path(__file__).resolve().parents[1]
    staff_dir = project_root / "staff"

    index = CapabilityIndex(staff_dir, allowed_tiers=("active", "experimental"))
    specialists = set(index.list_all_specialists())

    assert "habit-architect" in specialists
    assert "irony-detector" not in specialists


def _top(capabilities):
    index = CapabilityIndex(Path("staff"))
    matches = index.match_specialists(capabilities, min_score=0.3, max_results=3)
    return matches[0][0] if matches else None


# Capability pairs taken from a live planning run (2026-12-15) that went to the wrong roles.
@pytest.mark.parametrize(
    "capabilities, expected",
    [
        (["software architecture"], {"software-architect"}),
        (["software architecture", "system design"], {"software-architect"}),
        (["qa strategy", "test planning"], {"quality-control-specialist"}),
        (["data modeling", "software architecture"], {"software-architect", "data-analyst"}),
        (["market research", "competitive analysis"], {"market-analyst"}),
        (["copywriting", "brand messaging"], {"copywriter"}),
    ],
)
def test_capability_matching_uses_words_and_role_titles(capabilities, expected):
    assert _top(capabilities) in expected


def test_unrelated_capability_has_no_match():
    """No department-keyword noise: nothing on the roster covers this."""
    assert _top(["underwater basket weaving"]) is None


def _task(caps, suggested=None):
    from orchestrator.task_analyzer import Task
    return Task(id="t1", description="d", required_capabilities=caps, depends_on=[], priority=1,
                suggested_specialist=suggested)


def test_assign_keeps_planner_pick_with_its_real_score():
    index = CapabilityIndex(Path("staff"))
    task = _task(["copywriting"], suggested="data-analyst")

    assert index.assign(task, min_score=0.3, fallback="chief-of-staff") == "planner"
    assert task.assigned_specialist == "data-analyst"
    assert task.candidate_specialists[0][1] < 1.0
    assert ("copywriter", 1.0) in task.candidate_specialists


def test_assign_falls_back_when_nothing_matches():
    index = CapabilityIndex(Path("staff"))
    task = _task(["zzzz qqqq"])

    assert index.assign(task, min_score=0.3, fallback="chief-of-staff") == "fallback"
    assert task.candidate_specialists == [("chief-of-staff", 0.0)]
