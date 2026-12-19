"""Application configuration loaded from environment and optional .env file."""

from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Typed runtime settings for the application."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    app_env: Literal["dev", "test", "prod"] = "dev"
    log_level: str = "INFO"
    max_attempts: int = Field(default=3, ge=1, le=5)
    min_relevant_chunks: int = Field(default=2, ge=1)


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings."""

    return Settings()
