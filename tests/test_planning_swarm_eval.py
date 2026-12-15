"""Tests for the deterministic planning swarm eval harness."""

from workflows.planning_swarm_eval import DEFAULT_CASES_PATH, evaluate_suite, load_eval_suite


def test_planning_swarm_eval_suite_definition_exists():
    """The planning swarm eval suite should load cleanly."""
    suite = load_eval_suite(DEFAULT_CASES_PATH)

    assert suite.version == 1
    assert len(suite.cases) == 5


def test_planning_swarm_eval_suite_passes():
    """The current active roster should satisfy the starter eval suite."""
    summary = evaluate_suite(DEFAULT_CASES_PATH)

    assert summary["total_cases"] == 5
    assert summary["passed_cases"] == 5
    assert summary["passed_checks"] == summary["total_checks"]


def test_eval_assignment_honors_valid_planner_choice():
    from pathlib import Path
    from orchestrator.task_analyzer import Task
    from workflows.planning_swarm_eval import _assign_specialists

    tasks = _assign_specialists([
        Task(id="t1", description="d", required_capabilities=["copywriting"], depends_on=[], priority=1,
             suggested_specialist="data-analyst"),
        Task(id="t2", description="d", required_capabilities=["copywriting"], depends_on=[], priority=1,
             suggested_specialist="ghost"),
    ], Path("staff"))

    assert [t.assigned_specialist for t in tasks] == ["data-analyst", "copywriter"]
