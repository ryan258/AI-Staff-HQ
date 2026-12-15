"""Provider-free checks for the public planning CLI outcome contract."""

import pytest
from workflows import planning_swarm


@pytest.mark.parametrize("status, expected", [("COMPLETED", 0), ("FAILED", 1), ("BLOCKED", 1), ("UNKNOWN", 1)])
def test_cli_exit_reflects_terminal_outcome(monkeypatch, capsys, tmp_path, status, expected):
    monkeypatch.setattr("sys.argv", ["planning_swarm.py", "brief", "--output", str(tmp_path / "run")])
    monkeypatch.setattr(planning_swarm, "run_planning_swarm", lambda *args, **kwargs: {
        "status": status, "final_output": "retained result",
    })
    assert planning_swarm.main() == expected
    assert capsys.readouterr().out == "retained result\n"


def _fake_result(tmp_path):
    from orchestrator.task_analyzer import Task
    task = Task(id="task_1", description="Research", required_capabilities=[], depends_on=[], priority=1,
                assigned_specialist="market-analyst", result="Findings", status="completed")
    return {
        "status": "COMPLETED",
        "final_output": "Final plan",
        "log_path": str(tmp_path / "planning-swarm__resume-tool__20261215_100000_deadbeef.json"),
        "task_map": {"task_1": task},
    }


def test_cli_saves_run_folder_with_final_and_task_files(monkeypatch, capsys, tmp_path):
    monkeypatch.setattr("sys.argv", ["planning_swarm.py", "brief", "--output", str(tmp_path / "out")])
    monkeypatch.setattr(planning_swarm, "run_planning_swarm", lambda *a, **k: _fake_result(tmp_path))

    assert planning_swarm.main() == 0

    out = tmp_path / "out"
    assert (out / "final.md").read_text() == "Final plan\n"
    assert "Findings" in (out / "tasks" / "task_1-market-analyst.md").read_text()
    assert oct((out / "final.md").stat().st_mode & 0o777) == "0o600"
    captured = capsys.readouterr()
    assert captured.out == "Final plan\n"
    assert str(out) in captured.err


def test_cli_default_run_folder_sits_beside_run_log(monkeypatch, tmp_path):
    monkeypatch.setattr("sys.argv", ["planning_swarm.py", "brief"])
    monkeypatch.setattr(planning_swarm, "run_planning_swarm", lambda *a, **k: _fake_result(tmp_path))

    planning_swarm.main()

    assert (tmp_path / "planning-swarm__resume-tool__20261215_100000_deadbeef" / "final.md").exists()


def test_cli_reads_brief_from_stdin(monkeypatch, tmp_path):
    import io
    seen = {}
    monkeypatch.setattr("sys.argv", ["planning_swarm.py", "--output", str(tmp_path / "o")])
    monkeypatch.setattr("sys.stdin", io.StringIO("Plan my week\n"))
    monkeypatch.setattr(planning_swarm, "run_planning_swarm",
                        lambda topic, **k: seen.setdefault("topic", topic) and _fake_result(tmp_path))

    planning_swarm.main()

    assert seen["topic"] == "Plan my week"


def test_cli_reads_brief_from_file(monkeypatch, tmp_path):
    brief = tmp_path / "brief.md"
    brief.write_text("Plan from file\n")
    seen = {}
    monkeypatch.setattr("sys.argv", ["planning_swarm.py", "-f", str(brief), "--output", str(tmp_path / "o")])
    monkeypatch.setattr(planning_swarm, "run_planning_swarm",
                        lambda topic, **k: seen.setdefault("topic", topic) and _fake_result(tmp_path))

    planning_swarm.main()

    assert seen["topic"] == "Plan from file"


def test_cli_rejects_missing_brief(monkeypatch):
    import io
    monkeypatch.setattr("sys.argv", ["planning_swarm.py"])
    monkeypatch.setattr("sys.stdin", io.StringIO(""))
    monkeypatch.setattr(planning_swarm, "run_planning_swarm", lambda *a, **k: pytest.fail("must not run"))
    with pytest.raises(SystemExit) as exc:
        planning_swarm.main()
    assert exc.value.code == 2


def test_cli_failure_saves_brief_and_prints_one_line(monkeypatch, capsys, tmp_path):
    """A planning/provider failure must not lose the brief or dump a traceback."""
    monkeypatch.setattr("sys.argv", ["planning_swarm.py", "Plan my week", "--output", str(tmp_path / "run")])

    def fail(*args, **kwargs):
        raise RuntimeError("Planning response could not be parsed")

    monkeypatch.setattr(planning_swarm, "run_planning_swarm", fail)

    assert planning_swarm.main() == 1
    err = capsys.readouterr().err
    assert "ERROR: planning swarm failed: Planning response could not be parsed" in err
    assert "Traceback" not in err
    assert (tmp_path / "run" / "brief.md").read_text() == "Plan my week\n"
    assert (tmp_path / "run" / "final.md").read_text().startswith("[ERROR]")


def test_cli_run_folder_keeps_the_brief(monkeypatch, tmp_path):
    monkeypatch.setattr("sys.argv", ["planning_swarm.py", "Plan my week", "--output", str(tmp_path / "run")])
    monkeypatch.setattr(planning_swarm, "run_planning_swarm", lambda *args, **kwargs: {
        "status": "COMPLETED", "final_output": "done", "run_id": kwargs.get("run_id"),
    })

    assert planning_swarm.main() == 0
    assert (tmp_path / "run" / "brief.md").read_text() == "Plan my week\n"


def test_stopped_run_points_final_md_to_completed_task_files(monkeypatch, capsys, tmp_path):
    """A budget stop before synthesis must not leave only an error: name the finished work."""
    from orchestrator.task_analyzer import Task

    def task(task_id, specialist, status):
        return Task(id=task_id, description="d", required_capabilities=[], depends_on=[], priority=1,
                    assigned_specialist=specialist, result="work", status=status)

    tasks = [task("task_1", "productivity-architect", "completed"),
             task("task_2", "copywriter", "completed"),
             task("task_3", "quality-control-specialist", "failed")]
    monkeypatch.setattr("sys.argv", ["planning_swarm.py", "Plan Sunday", "--output", str(tmp_path / "run")])
    monkeypatch.setattr(planning_swarm, "run_planning_swarm", lambda *args, **kwargs: {
        "status": "FAILED",
        "final_output": "[ERROR] Task halted: token budget exceeded before execution (24326 > 20000)",
        "task_map": {t.id: t for t in tasks},
        "run_id": "20261215_190119_5899c070",
    })

    assert planning_swarm.main() == 1

    final = (tmp_path / "run" / "final.md").read_text()
    assert final.startswith("[ERROR] Task halted")
    assert "- tasks/task_1-productivity-architect.md" in final
    assert "- tasks/task_2-copywriter.md" in final
    assert "quality-control-specialist" not in final
    assert "hqplan --resume 20261215_190119_5899c070" in final
    err = capsys.readouterr().err
    assert f"Most complete output: {tmp_path / 'run' / 'tasks' / 'task_2-copywriter.md'}" in err
    assert "To finish it: hqplan --resume 20261215_190119_5899c070" in err


def test_completed_run_final_md_has_no_task_list(tmp_path):
    from orchestrator.task_analyzer import Task

    done = Task(id="task_1", description="d", required_capabilities=[], depends_on=[], priority=1,
                assigned_specialist="copywriter", result="work", status="completed")
    planning_swarm.save_run_folder(
        {"status": "COMPLETED", "final_output": "plan", "task_map": {"task_1": done}}, tmp_path / "run")

    assert (tmp_path / "run" / "final.md").read_text() == "plan\n"


def _saved_logs(runs_dir):
    import os

    runs_dir.mkdir(parents=True)
    older = runs_dir / "planning-swarm__plan-week__20261201_000000_aaaaaaaa.json"
    newer = runs_dir / "planning-swarm__plan-sunday__20261215_000000_bbbbbbbb.json"
    for age, log in ((200, older), (100, newer)):
        log.write_text("{}")
        log.with_suffix("").mkdir()  # a real run saves a folder beside its log
        os.utime(log, (1_800_000_000 - age, 1_800_000_000 - age))
    return older, newer


def test_find_run_log_by_last_id_folder_or_path(mock_env):
    from tools.engine.config import get_config

    older, newer = _saved_logs(get_config().runs_dir)

    assert planning_swarm.find_run_log("last") == newer
    assert planning_swarm.find_run_log("20261201_000000_aaaaaaaa") == older
    assert planning_swarm.find_run_log(str(older.with_suffix(""))) == older
    assert planning_swarm.find_run_log(str(older)) == older
    with pytest.raises(FileNotFoundError):
        planning_swarm.find_run_log("20990101_000000_cccccccc")


def test_cli_resume_finishes_the_last_run_without_a_brief(mock_env, monkeypatch, tmp_path):
    from tools.engine.config import get_config

    _older, newer = _saved_logs(get_config().runs_dir)
    seen = {}

    def fake_run(*args, **kwargs):
        seen.update(kwargs)
        return {"status": "COMPLETED", "final_output": "plan", "user_brief": "Plan Sunday"}

    monkeypatch.setattr(planning_swarm, "run_planning_swarm", fake_run)
    monkeypatch.setattr("sys.argv", ["planning_swarm.py", "--resume", "--budget", "15000",
                                     "--output", str(tmp_path / "run")])

    assert planning_swarm.main() == 0
    assert seen["resume_log"] == newer
    assert seen["max_budget_tokens"] == 15000
    assert (tmp_path / "run" / "brief.md").read_text() == "Plan Sunday\n"


@pytest.mark.parametrize("problem", [FileNotFoundError("no saved planning run"), ValueError("already finished")])
def test_cli_resume_problem_is_one_line_and_exit_1(mock_env, monkeypatch, capsys, problem):
    def fail(*args, **kwargs):
        raise problem

    monkeypatch.setattr(planning_swarm, "find_run_log", fail)
    monkeypatch.setattr("sys.argv", ["planning_swarm.py", "--resume"])

    assert planning_swarm.main() == 1
    err = capsys.readouterr().err
    assert f"ERROR: cannot resume: {problem}" in err
    assert "Traceback" not in err


def test_cli_missing_brief_file_is_a_usage_error(monkeypatch, tmp_path):
    monkeypatch.setattr("sys.argv", ["planning_swarm.py", "-f", str(tmp_path / "missing.md")])

    with pytest.raises(SystemExit) as exit_info:
        planning_swarm.main()

    assert exit_info.value.code == 2
