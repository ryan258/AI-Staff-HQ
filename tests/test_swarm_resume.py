"""Resume a stopped planning run: finished tasks keep their results, the rest run."""

import json
from pathlib import Path

import pytest

from orchestrator.execution_planner import ExecutionPlanner
from orchestrator.swarm_runner import SwarmRunner
from orchestrator.task_analyzer import Task, TaskBreakdown
from workflows.schemas.swarm import SwarmConfig

RUN_ID = "20261215_190119_5899c070"


def _task(task_id, depends_on, specialist, status, result):
    return Task(id=task_id, description=f"do {task_id}", required_capabilities=["writing"],
                depends_on=depends_on, priority=1, assigned_specialist=specialist,
                candidate_specialists=[(specialist, 1.0)], result=result, status=status)


def _stopped_run_log(tmp_path, **overrides):
    """Save, through the real log writer, a run the budget stopped before task_3."""
    tasks = [
        _task("task_1", [], "productivity-architect", "completed", "goals"),
        _task("task_2", ["task_1"], "copywriter", "completed", "draft plan"),
        _task("task_3", ["task_2"], "quality-control-specialist", "failed",
              "[ERROR] Task halted: token budget exceeded before execution"),
    ]
    state = {
        "run_id": RUN_ID,
        "workflow_name": "planning-swarm",
        "log_title": "Plan Sunday",
        "user_brief": "Plan Sunday",
        "status": "FAILED",
        "steps": [{"step": "planning"}],
        "task_map": {task.id: task for task in tasks},
        "execution_plan": ExecutionPlanner().create_execution_plan(tasks),
        "task_breakdown": TaskBreakdown(tasks=tasks, original_brief="Plan Sunday",
                                        raw_response="", parse_success=True),
        "completed_task_ids": ["task_1", "task_2"],
        "failed_task_ids": ["task_3"],
        "blocked_task_ids": [],
        "completed_waves": [1, 2, 3],
        "budget_exceeded": True,
        "total_tokens_used": 19000,
        "budget_ledger": {"limit": 20000, "used": 19000},
        "final_output": "[ERROR] Task halted: token budget exceeded before execution",
    }
    state.update(overrides)
    runner = SwarmRunner(Path("staff"), config=SwarmConfig(), log_dir=tmp_path / "runs")
    return runner._persist_log(state)


def _recording_runner(log, calls, budget=50000):
    class Agent:
        def __init__(self, slug):
            self.slug = slug

        def query(self, prompt, *, max_tokens=None):
            calls.append((self.slug, prompt))
            return f"{self.slug} output"

    runner = SwarmRunner(Path("staff"), config=SwarmConfig(max_budget_tokens=budget), log_dir=log.parent)
    runner.get_agent = lambda slug, **_kwargs: Agent(slug)
    return runner


def test_resume_runs_only_unfinished_tasks_then_synthesis(tmp_path):
    log = _stopped_run_log(tmp_path)
    calls = []

    state = _recording_runner(log, calls).resume_swarm(log)

    assert [slug for slug, _ in calls] == ["quality-control-specialist", "chief-of-staff"]
    assert "draft plan" in calls[0][1]  # the saved result is reused as context
    assert state["status"] == "COMPLETED"
    assert state["run_id"] == RUN_ID
    assert state["task_map"]["task_1"].result == "goals"
    assert state["task_map"]["task_3"].status == "completed"
    assert sorted(state["completed_task_ids"]) == ["task_1", "task_2", "task_3"]
    assert state["failed_task_ids"] == []
    assert state["budget_ledger"]["limit"] == 50000
    assert state["budget_ledger"]["used"] < 19000  # the resumed part gets a fresh budget
    assert state["resumed_from_tokens"] == 19000
    assert json.loads(log.read_text())["status"] == "COMPLETED"  # same log, updated


def test_resume_refuses_a_finished_run(tmp_path):
    log = _stopped_run_log(tmp_path, status="COMPLETED")

    with pytest.raises(ValueError, match="already finished"):
        _recording_runner(log, []).resume_swarm(log)


def test_resume_refuses_a_run_stopped_before_its_plan(tmp_path):
    log = _stopped_run_log(tmp_path, execution_plan=None, task_map={})

    with pytest.raises(ValueError, match="no saved plan"):
        _recording_runner(log, []).resume_swarm(log)
