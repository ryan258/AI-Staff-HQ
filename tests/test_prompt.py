"""Tests for PromptBuilder (tools/engine/prompt.py)."""

import pytest

from tools.engine.prompt import PromptBuilder
from tools.engine.schemas import SpecialistSchema


@pytest.fixture
def specialist_data():
    """Minimal valid specialist data with a deep_dive-nested workflow field,
    matching the real shape used across staff/*/*.yaml (e.g.
    pricing-strategist.yaml's `deep_dive.pricing_strategy_workflow`)."""
    return {
        "version": "1.2",
        "specialist": "Test Specialist",
        "motto": "Ship it.",
        "core_identity": {
            "role": "Test Engineer",
            "personality": "Methodical",
            "expertise": ["Testing"],
            "communication_style": "Direct",
        },
        "core_capabilities": [
            {"name": "Testing", "description": "Writes tests", "tasks": ["Write unit tests"]},
        ],
        "integration_points": {
            "primary_collaborations": ["QA Lead"],
        },
        "activation_patterns": [
            {"type": "Test Request", "pattern": "Test Specialist, test X.", "examples": ["Test Specialist, test the login flow."]},
        ],
        "performance_standards": {
            "quality_indicators": ["No flaky tests"],
            "success_metrics": ["Coverage up"],
        },
        "deep_dive": {
            "typical_deliverables": [
                {"category": "Reports", "items": ["Test report"]},
            ],
            "specialized_knowledge_areas": [
                {"area": "Testing", "skills": ["pytest"]},
            ],
            "test_strategy_workflow": [
                {"phase": "Plan", "steps": ["Write test plan"]},
                {"phase": "Execute", "steps": ["Run tests", "Record results"]},
            ],
        },
    }


def test_workflow_section_renders_deep_dive_nested_workflow(specialist_data):
    """Regression test: workflow fields are declared nested under deep_dive
    in every current specialist YAML, not at the top level. The prompt must
    surface them, not silently drop them."""
    spec = SpecialistSchema(**specialist_data)
    prompt = PromptBuilder(spec).build_system_prompt()

    assert "## Standard Workflows" in prompt
    assert "Test Strategy Workflow" in prompt
    assert "### Plan" in prompt
    assert "Write test plan" in prompt
    assert "### Execute" in prompt
    assert "Record results" in prompt


def test_workflow_section_empty_when_no_workflow_fields():
    """No _workflow/_process field anywhere means no Standard Workflows section."""
    data = {
        "version": "1.2",
        "specialist": "No Workflow Specialist",
        "motto": "N/A",
        "core_identity": {
            "role": "Role",
            "personality": "P",
            "expertise": ["X"],
            "communication_style": "C",
        },
        "core_capabilities": [{"name": "Cap", "description": "D"}],
        "integration_points": {"primary_collaborations": ["Someone"]},
        "activation_patterns": [],
        "performance_standards": {"quality_indicators": ["Q"], "success_metrics": ["S"]},
    }
    spec = SpecialistSchema(**data)
    prompt = PromptBuilder(spec).build_system_prompt()

    assert "## Standard Workflows" not in prompt


def test_grounding_section_present_and_last(specialist_data):
    spec = SpecialistSchema(**specialist_data)
    prompt = PromptBuilder(spec).build_system_prompt(include_reference=True)

    assert "## Grounding" in prompt
    assert prompt.rstrip().endswith("that is what the request calls for.")
    # Grounding must be the final section.
    assert prompt.index("## Grounding") > prompt.index("## Quality Standards")
    assert prompt.index("## Grounding") > prompt.rindex("## Example Requests")


def test_activation_section_labeled_as_reference_only(specialist_data):
    spec = SpecialistSchema(**specialist_data)
    prompt = PromptBuilder(spec).build_system_prompt(include_reference=True)

    assert "## Example Requests (reference only)" in prompt
    assert "## Activation Patterns" not in prompt


def test_quality_standards_section_is_actionable(specialist_data):
    spec = SpecialistSchema(**specialist_data)
    prompt = PromptBuilder(spec).build_system_prompt()

    assert "Apply these before finalizing your response:" in prompt


def test_success_metrics_are_reference_only(specialist_data):
    """Agency-style outcome metrics are catalog data, not per-call instructions."""
    builder = PromptBuilder(SpecialistSchema(**specialist_data))
    compact = builder.build_system_prompt()

    assert "Success Metrics" not in compact
    assert "Coverage up" not in compact
    assert "**Quality Indicators**" in compact
    assert "Coverage up" in builder.build_system_prompt(include_reference=True)


def test_default_prompt_keeps_expertise_and_workflow_without_catalog_noise(specialist_data):
    prompt = PromptBuilder(SpecialistSchema(**specialist_data)).build_system_prompt()

    for required in ["Test Engineer", "Write unit tests", "Write test plan", "Record results", "No flaky tests"]:
        assert required in prompt
    for reference in ["Ship it.", "Methodical", "QA Lead", "Test report", "test the login flow."]:
        assert reference not in prompt
    assert "## Working Contract" in prompt
    assert "Follow the requested task and output format" in prompt
    assert "Distinguish evidence, assumptions, and unknowns" in prompt
    assert "lettered choices" in prompt
    assert prompt.index("## Working Contract") < prompt.index("## Grounding")


def test_reference_mode_restores_catalog_without_changing_specialist_data(specialist_data):
    specialist = SpecialistSchema(**specialist_data)
    original = specialist.model_dump()
    builder = PromptBuilder(specialist)

    compact = builder.build_system_prompt()
    reference = builder.build_system_prompt(include_reference=True)

    for restored in ["Ship it.", "Methodical", "QA Lead", "Test report", "test the login flow."]:
        assert restored in reference
    assert len(compact) < len(reference)
    assert specialist.model_dump() == original
    assert builder.build_system_prompt() == compact


def test_decision_rules_render_before_working_contract(specialist_data):
    """Specific decision rules are the part of a briefing that measurably
    changes output, so they appear in the default prompt near the contract."""
    specialist_data["decision_rules"] = [
        "State the cost floor before proposing a price.",
        "Recommend one option; compare at most two alternatives.",
    ]
    prompt = PromptBuilder(SpecialistSchema(**specialist_data)).build_system_prompt()

    assert "## Decision Rules" in prompt
    assert "- State the cost floor before proposing a price." in prompt
    assert "- Recommend one option; compare at most two alternatives." in prompt
    assert prompt.index("## Decision Rules") < prompt.index("## Working Contract")


def test_decision_rules_also_present_in_reference_mode(specialist_data):
    specialist_data["decision_rules"] = ["Name the data-loss risk."]
    prompt = PromptBuilder(SpecialistSchema(**specialist_data)).build_system_prompt(include_reference=True)
    assert "- Name the data-loss risk." in prompt


def test_no_decision_rules_section_without_rules(specialist_data):
    prompt = PromptBuilder(SpecialistSchema(**specialist_data)).build_system_prompt()
    assert "## Decision Rules" not in prompt


@pytest.mark.parametrize("bad", [[""], ["   "], "one rule as a string"])
def test_decision_rules_rejects_blank_or_non_list(specialist_data, bad):
    specialist_data["decision_rules"] = bad
    with pytest.raises(ValueError):
        SpecialistSchema(**specialist_data)


def test_boundaries_render_between_rules_and_contract(specialist_data):
    """The blog's persona contract: what the role does not own, and when to stop for a person."""
    specialist_data["decision_rules"] = ["Name the data-loss risk."]
    specialist_data["does_not_own"] = ["Setting prices"]
    specialist_data["escalate_when"] = ["The request needs a medical judgement"]
    prompt = PromptBuilder(SpecialistSchema(**specialist_data)).build_system_prompt()

    assert "## Boundaries" in prompt
    assert "- Setting prices" in prompt
    assert "- The request needs a medical judgement" in prompt
    assert prompt.index("## Decision Rules") < prompt.index("## Boundaries") < prompt.index("## Working Contract")


def test_no_boundaries_section_without_boundaries(specialist_data):
    prompt = PromptBuilder(SpecialistSchema(**specialist_data)).build_system_prompt()
    assert "## Boundaries" not in prompt


def test_working_contract_flags_role_change_text(specialist_data):
    prompt = PromptBuilder(SpecialistSchema(**specialist_data)).build_system_prompt()
    assert "change your role" in prompt and "point it out" in prompt


@pytest.mark.parametrize("field", ["does_not_own", "escalate_when"])
def test_boundary_lists_reject_blank_entries(specialist_data, field):
    specialist_data[field] = ["  "]
    with pytest.raises(ValueError):
        SpecialistSchema(**specialist_data)
