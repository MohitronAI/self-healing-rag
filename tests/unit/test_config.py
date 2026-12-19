"""Unit tests for application settings."""

from __future__ import annotations

from collections.abc import Iterator

import pytest
from pydantic import ValidationError

from self_healing_rag.config import Settings, get_settings


@pytest.fixture(autouse=True)
def clear_settings_cache() -> Iterator[None]:
    """Ensure settings cache does not leak between tests."""

    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


def test_defaults_load_correctly(monkeypatch: pytest.MonkeyPatch) -> None:
    """Settings should load with documented defaults."""

    monkeypatch.delenv("APP_ENV", raising=False)
    monkeypatch.delenv("LOG_LEVEL", raising=False)
    monkeypatch.delenv("MAX_ATTEMPTS", raising=False)
    monkeypatch.delenv("MIN_RELEVANT_CHUNKS", raising=False)

    settings = Settings(_env_file=None)

    assert settings.app_env == "dev"
    assert settings.log_level == "INFO"
    assert settings.max_attempts == 3
    assert settings.min_relevant_chunks == 2


def test_env_overrides_work(monkeypatch: pytest.MonkeyPatch) -> None:
    """Environment variables should override defaults."""

    monkeypatch.setenv("APP_ENV", "test")
    monkeypatch.setenv("LOG_LEVEL", "DEBUG")
    monkeypatch.setenv("MAX_ATTEMPTS", "5")
    monkeypatch.setenv("MIN_RELEVANT_CHUNKS", "4")

    settings = get_settings()

    assert settings.app_env == "test"
    assert settings.log_level == "DEBUG"
    assert settings.max_attempts == 5
    assert settings.min_relevant_chunks == 4


@pytest.mark.parametrize("value", ["0", "9"])
def test_invalid_max_attempts_raises_validation_error(
    monkeypatch: pytest.MonkeyPatch, value: str
) -> None:
    """max_attempts outside the allowed range should fail validation."""

    monkeypatch.setenv("MAX_ATTEMPTS", value)
    monkeypatch.delenv("MIN_RELEVANT_CHUNKS", raising=False)

    with pytest.raises(ValidationError):
        Settings(_env_file=None)


def test_invalid_min_relevant_chunks_raises_validation_error(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """min_relevant_chunks below 1 should fail validation."""

    monkeypatch.setenv("MIN_RELEVANT_CHUNKS", "0")

    with pytest.raises(ValidationError):
        Settings(_env_file=None)
