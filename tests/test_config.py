"""Tests for configuration management."""

import pytest
from pydantic import ValidationError
from tools.engine.config import Config, get_config, reset_config

def test_config_defaults():
    """Test default configuration values."""
    reset_config()
    config = Config()
    
    # Defaults
    assert config.max_history_turns == 20
    assert config.default_temperature == 0.7
    assert config.save_sessions is True
    assert config.openrouter_base_url == "https://openrouter.ai/api/v1"

def test_config_from_env(mock_env):
    """Test loading configuration from environment variables."""
    reset_config()
    config = get_config()
    
    assert config.openrouter_api_key == "sk-mock-key"
    assert config.default_model == "mock/model"
    assert config.session_dir == mock_env / ".ai-staff-hq" / "sessions"

def test_api_key_validation(monkeypatch):
    """Test API key validation logic."""
    reset_config()
    
    # No keys
    monkeypatch.delenv("OPENROUTER_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    
    config = Config()
    assert config.validate_api_keys() is False
    
    # One key
    monkeypatch.setenv("OPENROUTER_API_KEY", "sk-test")
    config = Config()
    assert config.validate_api_keys() is True


def test_execution_bounds_defaults(mock_env):
    config = get_config()

    assert config.agent_model_call_limit == 8
    assert config.agent_tool_call_limit == 16
    assert config.agent_recursion_limit == 64
    assert config.prompt_include_reference is False


def test_execution_bounds_from_environment(mock_env, monkeypatch):
    monkeypatch.setenv("AGENT_MODEL_CALL_LIMIT", "3")
    monkeypatch.setenv("AGENT_TOOL_CALL_LIMIT", "5")
    monkeypatch.setenv("AGENT_RECURSION_LIMIT", "32")
    monkeypatch.setenv("PROMPT_INCLUDE_REFERENCE", "true")
    monkeypatch.setenv("REQUEST_TIMEOUT_SECONDS", "15")
    monkeypatch.setenv("MAX_RETRIES", "0")
    config = get_config()

    assert config.agent_model_call_limit == 3
    assert config.agent_tool_call_limit == 5
    assert config.agent_recursion_limit == 32
    assert config.prompt_include_reference is True
    assert config.request_timeout_seconds == 15
    assert config.max_retries == 0


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("agent_model_call_limit", 0),
        ("agent_model_call_limit", -1),
        ("agent_tool_call_limit", 0),
        ("agent_tool_call_limit", -1),
        ("agent_recursion_limit", 0),
        ("agent_recursion_limit", -1),
        ("request_timeout_seconds", 0),
        ("request_timeout_seconds", -1),
        ("request_timeout_seconds", float("inf")),
        ("request_timeout_seconds", float("nan")),
        ("max_retries", -1),
    ],
)
def test_invalid_execution_bounds_are_rejected(mock_env, field, value):
    with pytest.raises(ValidationError, match=field):
        Config(**{field: value})


def test_session_dirs_expand_home(mock_env, monkeypatch):
    """`~` in SESSION_DIR / RUN_SESSION_DIR (as documented in .env.example) expands."""
    from tools.engine import config as config_module
    monkeypatch.setenv("SESSION_DIR", "~/chats")
    monkeypatch.setenv("RUN_SESSION_DIR", "~/runs")
    config_module._config = None
    cfg = config_module.get_config()
    assert cfg.session_dir == mock_env / "chats"
    assert cfg.run_session_dir == mock_env / "runs"
