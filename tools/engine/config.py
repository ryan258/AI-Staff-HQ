"""Configuration management for AI Staff HQ."""

from pathlib import Path
from typing import Optional
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    """Application configuration from environment variables."""

    # OpenRouter Configuration
    openrouter_api_key: str = ""
    openrouter_base_url: str = "https://openrouter.ai/api/v1"
    default_model: str = ""

    # Direct Provider Keys (Fallback/Optional)
    openai_api_key: str = ""
    # NOTE: anthropic_api_key is accepted for forward-compatibility but is NOT
    # consumed by ModelRouter (which speaks OpenRouter / OpenAI). It is therefore
    # deliberately excluded from validate_api_keys() so config does not claim a
    # usable key it cannot actually route through.
    anthropic_api_key: str = ""

    # Agent Configuration
    max_history_turns: int = 20
    max_context_tokens: int = 32000
    default_temperature: float = 0.7
    # Bound every model call so a hung provider cannot stall a swarm.
    request_timeout_seconds: float = Field(default=120.0, gt=0, allow_inf_nan=False)
    max_retries: int = Field(default=2, ge=0)
    # Per-query tool-agent limits are separate from per-request network retries.
    agent_model_call_limit: int = Field(default=8, gt=0)
    agent_tool_call_limit: int = Field(default=16, gt=0)
    agent_recursion_limit: int = Field(default=64, gt=0)
    prompt_include_reference: bool = False

    # Session Storage
    # We use a factory or validator to allow dynamic Home resolution
    session_dir: Path = None  # type: ignore
    save_sessions: bool = True
    # Workflow/swarm agent transcripts, kept apart so `--resume last` finds chats.
    run_session_dir: Path = Field(default=None, validate_default=True)  # type: ignore

    # Planning-swarm/graph run logs and saved run folders.
    runs_dir: Path = Field(default=None, validate_default=True)  # type: ignore

    @field_validator("runs_dir", mode="before")
    @classmethod
    def set_runs_dir(cls, v: Optional[Path]) -> Path:
        if v is not None:
            return Path(v).expanduser()
        return Path.home() / ".ai-staff-hq" / "runs"

    @field_validator("run_session_dir", mode="before")
    @classmethod
    def set_run_session_dir(cls, v: Optional[Path]) -> Path:
        if v is not None:
            return Path(v).expanduser()
        return Path.home() / ".ai-staff-hq" / "run-sessions"

    @field_validator("session_dir", mode="before")
    @classmethod
    def set_session_dir(cls, v: Optional[Path]) -> Path:
        if v is not None:
            return Path(v).expanduser()
        return Path.home() / ".ai-staff-hq" / "sessions"

    # CLI Preferences
    rich_output: bool = True
    debug: bool = False

    # Logging
    # Resolved per instance (like the other dirs) so it follows HOME, not the
    # home directory at import time.
    log_dir: Path = Field(default=None, validate_default=True)  # type: ignore

    @field_validator("log_dir", mode="before")
    @classmethod
    def set_log_dir(cls, v: Optional[Path]) -> Path:
        if v is not None:
            return Path(v).expanduser()
        return Path.home() / ".ai-staff-hq" / "logs"

    # Interaction logs can contain health, project, and credential-like data.
    # Callers must opt in explicitly before anything is persisted.
    enable_logging: bool = False

    model_config = SettingsConfigDict(
        env_file=Path(__file__).parents[2] / ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    def validate_api_keys(self) -> bool:
        """Check if at least one *routable* API key is configured.

        Only OpenRouter and OpenAI keys are usable by ModelRouter, so an
        Anthropic-only configuration is intentionally treated as invalid.
        """
        return bool(self.openrouter_api_key or self.openai_api_key)


# Global config instance
_config: Optional[Config] = None


def get_config() -> Config:
    """Get or create the global configuration instance."""
    global _config
    if _config is None:
        _config = Config()
    return _config


def reset_config() -> None:
    """Reset global configuration (mainly for testing)."""
    global _config
    _config = None
