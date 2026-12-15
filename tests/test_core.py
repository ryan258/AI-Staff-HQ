"""Tests for core agent logic."""

import stat
import pytest
from typing import Any, Optional, Sequence
from unittest.mock import MagicMock

from tools.engine.config import get_config
from tools.engine.core import AgentExecutionError, SpecialistAgent, load_specialist
from tools.engine.state import ConversationState
from langchain.agents.middleware.model_call_limit import ModelCallLimitExceededError
from langchain.agents.middleware.tool_call_limit import ToolCallLimitExceededError
from langchain_core.callbacks import CallbackManagerForLLMRun
from langchain_core.language_models import BaseChatModel
from langchain_core.messages import BaseMessage, SystemMessage, HumanMessage, AIMessage
from langchain_core.outputs import ChatGeneration, ChatResult
from langchain_core.tools import tool

@pytest.fixture
def mock_yaml(tmp_path):
    """Create a mock specialist YAML file."""
    staff_dir = tmp_path / "staff" / "tech"
    staff_dir.mkdir(parents=True)
    
    yaml_content = """
specialist: "Tech Specialist"
version: "1.0"
motto: "Code is poetry."
core_identity:
  role: "Software Engineer"
  personality: "Logical"
  communication_style: "Direct"
  expertise:
    - "Python"
  key_behaviors:
    - "Unit testing"
core_capabilities:
  - name: "Coding"
    description: "Writing robust code"
    tasks: ["Write unit tests"]
  - name: "Debugging"
    description: "Troubleshooting issues"
integration_points:
  inputs:
    - "JIRA"
  outputs:
    - "PRs"
  requirements:
    - "Clear specs"
  primary_collaborations:
    - "Product Manager"
activation_patterns:
  - pattern: "Code Review"
    examples: ["Can you review this?"]
performance_standards:
  quality_indicators:
    - "Bug free"
  success_metrics:
    - "Time to merge"
  accuracy: "High"
  timeliness: "Fast"
  completeness: "Total"
models:
  primary: "mock-model"
"""
    yaml_file = staff_dir / "tech-lead.yaml"
    yaml_file.write_text(yaml_content)
    return yaml_file

@pytest.fixture
def mock_router(mocker, mock_llm):
    """Mock ModelRouter class to avoid loading config."""
    # Patch the class where it is imported in core.py
    mock_cls = mocker.patch("tools.engine.core.ModelRouter")
    mock_instance = mock_cls.return_value
    # Default behavior for select_model
    mock_instance.select_model.return_value = "mock/model"
    # Return the shared mock_llm
    mock_instance.create_llm.return_value = mock_llm
    return mock_instance

def test_agent_initialization(mock_env, mock_yaml, mock_llm, mock_router):
    """Test initializing a SpecialistAgent."""
    agent = SpecialistAgent(mock_yaml)
    
    # Verify properties
    assert agent.schema.specialist == "Tech Specialist"
    assert agent.department == "tech"
    # Should fallback to default_model from mock_env/config since config is empty
    assert agent.model_name == "mock/model" 

def test_agent_query(mock_env, mock_yaml, mock_llm, mock_router):
    """Test querying the agent."""
    agent = SpecialistAgent(mock_yaml)
    
    # Setup mock response
    mock_llm.invoke.return_value = AIMessage(content="Mock answer")
    
    response = agent.query("Hello")
    
    # Verify response
    assert response == "Mock answer"
    
    # Verify state updated (System + Human + AI)
    # Note: call_args captures reference to mutable list, so it sees 3 messages
    assert len(agent.state.messages) == 3
    assert isinstance(agent.state.messages[1], HumanMessage)
    assert isinstance(agent.state.messages[2], AIMessage)
    
    # Verify LLM called
    mock_llm.invoke.assert_called_once()
    # We trust the call happened with the list reference
    
    # Check manual deep copy logic if strict history is needed, but sufficient here


def test_agent_query_uses_semantic_markdown_log_name(mock_env, mock_yaml, mock_llm, mock_router):
    """Interaction logs should use semantic filenames for new sessions."""
    agent = SpecialistAgent(mock_yaml)
    agent.config.log_dir = mock_env / ".ai-staff-hq" / "logs"
    agent.config.enable_logging = True

    mock_llm.invoke.return_value = AIMessage(content="Logged answer")

    agent.query("Hello from the semantic log test")

    log_files = list(agent.config.log_dir.glob("*.md"))
    assert len(log_files) == 1
    assert log_files[0].name.startswith("tech-lead__hello-from-the-semantic-log-test__")
    assert log_files[0].name.endswith(f"__{agent.state.session_id}.md")


def test_interaction_logging_is_disabled_by_default(mock_env, mock_yaml, mock_llm, mock_router):
    """Private prompts must not be persisted unless logging is explicitly enabled."""
    agent = SpecialistAgent(mock_yaml)
    agent.config.log_dir = mock_env / ".ai-staff-hq" / "logs"

    mock_llm.invoke.return_value = AIMessage(content="private response")
    agent.query("private prompt")

    assert not agent.config.log_dir.exists()


def test_interaction_log_redacts_sensitive_content_and_is_private(
    mock_env, mock_yaml, mock_llm, mock_router
):
    """Opted-in interaction logs must redact secrets and use mode 0600."""
    agent = SpecialistAgent(mock_yaml)
    agent.config.log_dir = mock_env / ".ai-staff-hq" / "logs"
    agent.config.enable_logging = True
    mock_llm.invoke.return_value = AIMessage(
        content="response Bearer response-secret-token-1234567890"
    )

    prompt = "password: super-secret sk-or-v1-abcdef1234567890abcdef1234567890\n"
    prompt += "-----BEGIN PRIVATE KEY-----\nprivate-key-body\n-----END PRIVATE KEY-----"
    agent.query(prompt)

    log_file = next(agent.config.log_dir.glob("*.md"))
    assert stat.S_IMODE(log_file.stat().st_mode) == 0o600
    content = log_file.read_text(encoding="utf-8")
    assert "super-secret" not in log_file.name
    assert "super-secret" not in content
    assert "sk-or-v1-" not in content
    assert "private-key-body" not in content
    assert "response-secret-token" not in content
    assert "[REDACTED_PRIVATE_KEY]" in content

def test_load_specialist_factory(mock_env, mock_yaml, mock_llm):
    """Test the load_specialist factory function."""
    staff_dir = mock_yaml.parent.parent # staff/
    
    # Load by identifier
    agent = load_specialist("tech-lead", staff_dir)
    assert agent.schema.specialist == "Tech Specialist"
    
    # Load by path
    agent2 = load_specialist(str(mock_yaml), staff_dir)
    assert agent2.schema.specialist == "Tech Specialist"
    
    # Validation error for missing
    with pytest.raises(FileNotFoundError):
        load_specialist("missing-agent", staff_dir)


def test_agent_query_raises_on_llm_failure(mock_env, mock_yaml, mock_llm, mock_router):
    """Test that agent query raises AgentExecutionError on LLM failure."""
    from tools.engine.core import AgentExecutionError

    agent = SpecialistAgent(mock_yaml)
    mock_llm.invoke.side_effect = RuntimeError("Connection timeout")

    with pytest.raises(AgentExecutionError, match="Failed to get response from AI model"):
        agent.query("Hello")


def test_agent_query_raises_on_empty_reply(mock_env, mock_yaml, mock_llm, mock_router):
    """A reasoning model that spends its whole budget thinking must not count as an answer."""
    from tools.engine.core import AgentExecutionError

    agent = SpecialistAgent(mock_yaml)
    mock_llm.invoke.return_value = AIMessage(content="")

    with pytest.raises(AgentExecutionError, match="empty reply"):
        agent.query("Hello", max_tokens=16)
    assert not any(isinstance(m, AIMessage) for m in agent.state.messages)


def test_load_specialist_outside_staff_dir_rejected(mock_env, mock_yaml, mock_llm):
    """Test that load_specialist rejects paths outside the staff directory."""
    outside_dir = mock_env / "outside"
    outside_dir.mkdir(parents=True, exist_ok=True)
    outside_yaml = outside_dir / "external.yaml"
    outside_yaml.write_text(mock_yaml.read_text())

    staff_dir = mock_yaml.parent.parent

    with pytest.raises(PermissionError, match="must be inside staff directory"):
        load_specialist(str(outside_yaml), staff_dir)


class LoopingToolModel(BaseChatModel):
    """An offline model that never stops requesting the same harmless tool."""

    call_count: int = 0

    @property
    def _llm_type(self) -> str:
        return "offline-looping-tool-model"

    def bind_tools(self, tools: Sequence[Any], **kwargs: Any) -> BaseChatModel:
        return self

    def _generate(
        self,
        messages: list[BaseMessage],
        stop: Optional[list[str]] = None,
        run_manager: Optional[CallbackManagerForLLMRun] = None,
        **kwargs: Any,
    ) -> ChatResult:
        self.call_count += 1
        message = AIMessage(
            content="",
            tool_calls=[{
                "name": "counted_tool",
                "args": {},
                "id": f"call-{self.call_count}",
                "type": "tool_call",
            }],
        )
        return ChatResult(generations=[ChatGeneration(message=message)])


@pytest.mark.parametrize(
    ("model_limit", "tool_limit", "error_type", "expected_models", "expected_tools"),
    [
        (3, 16, ModelCallLimitExceededError, 3, 3),
        (8, 2, ToolCallLimitExceededError, 3, 2),
    ],
)
def test_looping_tool_agent_stops_at_configured_run_limit(
    mock_env, mock_yaml, mock_router, mocker,
    model_limit, tool_limit, error_type, expected_models, expected_tools,
):
    """Exercise the real LangGraph loop and middleware without any provider calls."""
    config = get_config()
    config.agent_model_call_limit = model_limit
    config.agent_tool_call_limit = tool_limit
    model = LoopingToolModel()
    mock_router.create_llm.return_value = model
    tool_calls = []

    @tool
    def counted_tool() -> str:
        """Record one harmless invocation for an execution-limit test."""
        tool_calls.append("called")
        return "Keep going"

    agent = SpecialistAgent(mock_yaml, tools=[counted_tool])
    save = mocker.spy(agent.state, "save")

    # A new query gets its own allowance even after a previous query failed.
    for run in range(1, 3):
        with pytest.raises(AgentExecutionError) as caught:
            agent.query("Keep calling the tool")
        assert isinstance(caught.value.__cause__, error_type)
        assert model.call_count == expected_models * run
        assert len(tool_calls) == expected_tools * run

    assert not any(isinstance(message, AIMessage) for message in agent.state.messages)
    save.assert_not_called()


def test_token_limited_tool_agent_keeps_execution_bounds(
    mock_env, mock_yaml, mock_llm, mock_router, mocker,
):
    config = get_config()
    config.agent_model_call_limit = 3
    config.agent_tool_call_limit = 5
    config.agent_recursion_limit = 32
    regular_executor, limited_executor = MagicMock(), MagicMock()
    factory = mocker.patch(
        "tools.engine.core.create_agent", side_effect=[regular_executor, limited_executor]
    )
    limited_executor.invoke.side_effect = lambda payload, **kwargs: {
        "messages": [*payload["messages"], AIMessage(content="Bounded answer")]
    }
    tool_stub = MagicMock()
    agent = SpecialistAgent(mock_yaml, tools=[tool_stub])

    assert agent.query("Hello", max_tokens=100) == "Bounded answer"

    assert factory.call_count == 2
    for call in factory.call_args_list:
        assert call.kwargs["tools"] == [tool_stub]
        model_limiter, tool_limiter = call.kwargs["middleware"]
        assert model_limiter.run_limit == 3
        assert tool_limiter.run_limit == 5
        assert model_limiter.exit_behavior == tool_limiter.exit_behavior == "error"
    mock_llm.model_copy.assert_called_once_with(update={"max_tokens": 100})
    assert factory.call_args_list[1].args[0] is mock_llm.model_copy.return_value
    assert limited_executor.invoke.call_args.kwargs["config"] == {"recursion_limit": 32}
    regular_executor.invoke.assert_not_called()


@pytest.mark.parametrize("use_tools", [False, True])
@pytest.mark.parametrize("saved_system_prompt", [None, "Outdated specialist instructions"])
def test_resumed_queries_refresh_prompt_without_rewriting_history(
    mock_env, mock_yaml, mock_llm, mock_router, mocker, use_tools, saved_system_prompt,
):
    seed = ConversationState(mock_yaml.stem)
    history = [HumanMessage(content="Earlier question"), AIMessage(content="Earlier answer")]
    if saved_system_prompt is not None:
        history.insert(0, SystemMessage(content=saved_system_prompt))
    for message in history:
        seed.add_message(message)
    seed.save()

    executor = mocker.patch("tools.engine.core.create_agent").return_value
    executor.invoke.side_effect = lambda payload, **kwargs: {
        "messages": [*payload["messages"], AIMessage(content="Current answer")]
    }
    mock_llm.invoke.return_value = AIMessage(content="Current answer")
    agent = SpecialistAgent(
        mock_yaml,
        session_id=seed.session_id,
        tools=[MagicMock()] if use_tools else None,
    )

    assert agent.query("Current question") == "Current answer"

    sent = (executor.invoke.call_args.args[0]["messages"] if use_tools
            else mock_llm.invoke.call_args.args[0])
    assert sent[0].content == agent.system_prompt
    assert isinstance(sent[0], SystemMessage)
    assert [message.content for message in sent[1:]] == [
        "Earlier question", "Earlier answer", "Current question"
    ]
    assert [message.content for message in agent.state.messages[:len(history)]] == [
        message.content for message in history
    ]
    assert agent.state.messages[-1].content == "Current answer"


def test_failed_query_leaves_no_orphan_user_message(mock_env, mock_yaml, mock_llm, mock_router):
    """A provider failure must not leave the user's message behind in context or transcript."""
    agent = SpecialistAgent(mock_yaml)
    mock_llm.invoke.side_effect = RuntimeError("provider down")
    with pytest.raises(AgentExecutionError):
        agent.query("first try")

    mock_llm.invoke.side_effect = None
    mock_llm.invoke.return_value = AIMessage(content="fine")
    agent.query("second try")

    contents = [m.content for m in agent.state.messages[1:]]
    assert contents == ["second try", "fine"]
    restored = ConversationState(agent.state.specialist_slug, session_id=agent.state.session_id)
    assert restored.load()
    assert [m.content for m in restored.messages[1:]] == ["second try", "fine"]


def test_load_specialist_accepts_allow_external_path_for_slugs(mock_env, mock_yaml, mock_llm):
    """allow_external_path is a loader option and must never reach SpecialistAgent."""
    staff_dir = mock_yaml.parent.parent
    agent = load_specialist("tech-lead", staff_dir, allow_external_path=True)
    assert agent.schema.specialist == "Tech Specialist"


def test_load_specialist_allows_explicit_external_path(mock_env, mock_yaml, mock_llm):
    """An explicit opt-in loads a definition outside staff/."""
    outside = mock_env / "outside"
    outside.mkdir()
    external = outside / "external.yaml"
    external.write_text(mock_yaml.read_text())
    agent = load_specialist(str(external), mock_yaml.parent.parent, allow_external_path=True)
    assert agent.schema.specialist == "Tech Specialist"
