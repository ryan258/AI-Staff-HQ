"""Offline CLI tests for selected-file and whole-roster specialist validation."""

import pytest

from tools import validate_specialist


@pytest.fixture
def roster(tmp_path, monkeypatch):
    staff_dir = tmp_path / "staff" / "tech"
    staff_dir.mkdir(parents=True)
    valid = staff_dir / "valid.yaml"
    valid.write_text(
        """specialist: Test Specialist
version: '1.0'
motto: Useful answers
core_identity:
  role: Software Engineer
  personality: Logical
  communication_style: Direct
  expertise: [Python]
  key_behaviors: [Unit testing]
core_capabilities:
  - name: Coding
    description: Write robust code
    tasks: [Write unit tests]
integration_points:
  inputs: [Requests]
  outputs: [Answers]
  requirements: [Clear scope]
  primary_collaborations: [Product Manager]
activation_patterns:
  - pattern: Code review
    examples: [Review this code]
performance_standards:
  quality_indicators: [Correctness]
  success_metrics: [Task completed]
  accuracy: High
  timeliness: Fast
  completeness: Total
models:
  primary: mock-model
""",
        encoding="utf-8",
    )
    invalid = staff_dir / "invalid.yaml"
    invalid.write_text("specialist: Missing required fields\n", encoding="utf-8")
    monkeypatch.setattr(
        validate_specialist, "__file__", str(tmp_path / "tools" / "validate_specialist.py")
    )
    return valid, invalid


def test_cli_selected_file_skips_invalid_sibling(roster, monkeypatch, capsys):
    valid, invalid = roster
    monkeypatch.setattr("sys.argv", ["validate_specialist.py", str(valid)])

    with pytest.raises(SystemExit) as result:
        validate_specialist.main()

    assert result.value.code == 0
    output = capsys.readouterr().out
    assert str(valid) in output
    assert str(invalid) not in output
    assert "1 Passed, 0 Failed" in output


def test_multiple_explicit_files_validate_only_selected_paths(roster, capsys):
    valid, invalid = roster
    second = valid.with_name("second.yaml")
    second.write_text(valid.read_text(encoding="utf-8"), encoding="utf-8")

    with pytest.raises(SystemExit) as result:
        validate_specialist.main([str(valid), str(second)])

    assert result.value.code == 0
    output = capsys.readouterr().out
    assert str(valid) in output
    assert str(second) in output
    assert str(invalid) not in output
    assert "2 Passed, 0 Failed" in output


@pytest.mark.parametrize("target_kind", ["invalid", "missing", "directory"])
def test_invalid_explicit_target_fails(roster, capsys, target_kind):
    valid, invalid = roster
    target = {
        "invalid": invalid,
        "missing": valid.with_name("missing.yaml"),
        "directory": valid.parent,
    }[target_kind]

    with pytest.raises(SystemExit) as result:
        validate_specialist.main([str(target)])

    assert result.value.code == 1
    output = capsys.readouterr().out
    assert str(target) in output
    assert "0 Passed, 1 Failed" in output


def test_no_targets_preserves_whole_roster_validation(roster, capsys):
    valid, invalid = roster

    with pytest.raises(SystemExit) as result:
        validate_specialist.main([])

    assert result.value.code == 1
    output = capsys.readouterr().out
    assert str(valid) in output
    assert str(invalid) in output
    assert "1 Passed, 1 Failed" in output


def test_active_specialist_without_decision_rules_fails(roster, monkeypatch, capsys):
    from tools.engine.roster import RosterConfig

    valid, _invalid = roster
    monkeypatch.setattr(validate_specialist, "load_roster_config", lambda: RosterConfig(active=["valid"]))

    assert validate_specialist.validate_specialist(str(valid)) is False
    assert "active specialists need decision_rules" in capsys.readouterr().out


def test_unknown_collaborator_and_unlisted_file_are_warnings(roster, capsys):
    valid, _invalid = roster

    assert validate_specialist.validate_specialist(str(valid)) is True
    output = capsys.readouterr().out
    assert "collaborators with no specialist file: Product Manager" in output
    assert "not listed in config/specialist_roster.yaml" in output


def test_active_specialist_needs_every_contract_part(roster, monkeypatch, capsys):
    from tools.engine.roster import RosterConfig

    valid, _invalid = roster
    monkeypatch.setattr(validate_specialist, "load_roster_config", lambda: RosterConfig(active=["valid"]))

    assert validate_specialist.validate_specialist(str(valid)) is False
    output = capsys.readouterr().out
    for field in ("decision_rules", "does_not_own", "escalate_when"):
        assert f"active specialists need {field}" in output
