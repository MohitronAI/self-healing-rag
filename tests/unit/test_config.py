"""Unit tests for application settings."""

from __future__ import annotations

from collections.abc import Iterator
from typing import cast

import pytest
from pydantic import ValidationError

from self_healing_rag.config import LogLevel, Settings, get_settings


@pytest.fixture(autouse=True)
def clear_settings_cache() -> Iterator[None]:
    """Ensure settings cache does not leak between tests."""

    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


def _clear_settings_env(monkeypatch: pytest.MonkeyPatch) -> None:
    """Remove all Settings-related environment variables."""

    for name in ("APP_ENV", "LOG_LEVEL", "MAX_ATTEMPTS", "MIN_RELEVANT_CHUNKS"):
        monkeypatch.delenv(name, raising=False)


def test_defaults_load_correctly(monkeypatch: pytest.MonkeyPatch) -> None:
    """Settings should load with documented defaults."""

    _clear_settings_env(monkeypatch)

    settings = Settings(_env_file=None)

    assert settings.app_env == "dev"
    assert settings.log_level == "INFO"
    assert settings.max_attempts == 3
    assert settings.min_relevant_chunks == 2


def test_env_overrides_work(monkeypatch: pytest.MonkeyPatch) -> None:
    """Environment variables should override defaults."""

    _clear_settings_env(monkeypatch)
    monkeypatch.setenv("APP_ENV", "test")
    monkeypatch.setenv("LOG_LEVEL", "DEBUG")
    monkeypatch.setenv("MAX_ATTEMPTS", "5")
    monkeypatch.setenv("MIN_RELEVANT_CHUNKS", "4")

    settings = Settings(_env_file=None)

    assert settings.app_env == "test"
    assert settings.log_level == "DEBUG"
    assert settings.max_attempts == 5
    assert settings.min_relevant_chunks == 4


def test_get_settings_is_cached(monkeypatch: pytest.MonkeyPatch) -> None:
    """get_settings returns the same object until its cache is cleared."""

    _clear_settings_env(monkeypatch)
    monkeypatch.setenv("APP_ENV", "test")

    first = get_settings()
    second = get_settings()
    assert first is second

    get_settings.cache_clear()
    third = get_settings()
    assert third is not first
    assert third.app_env == "test"


def test_lowercase_log_level_is_normalized(monkeypatch: pytest.MonkeyPatch) -> None:
    """Lowercase log levels should be accepted and normalised to uppercase."""

    _clear_settings_env(monkeypatch)
    settings = Settings(log_level=cast(LogLevel, "debug"), _env_file=None)
    assert settings.log_level == "DEBUG"


def test_invalid_log_level_raises_validation_error(monkeypatch: pytest.MonkeyPatch) -> None:
    """Unknown log levels should fail validation."""

    _clear_settings_env(monkeypatch)

    with pytest.raises(ValidationError):
        Settings(log_level=cast(LogLevel, "VERBOSE"), _env_file=None)


def test_non_string_log_level_is_not_uppercased(monkeypatch: pytest.MonkeyPatch) -> None:
    """Non-string log_level values bypass uppercasing and fail validation."""

    _clear_settings_env(monkeypatch)

    with pytest.raises(ValidationError):
        Settings.model_validate({"log_level": 123})


@pytest.mark.parametrize("value", ["0", "9"])
def test_invalid_max_attempts_raises_validation_error(
    monkeypatch: pytest.MonkeyPatch, value: str
) -> None:
    """max_attempts outside the allowed range should fail validation."""

    _clear_settings_env(monkeypatch)
    monkeypatch.setenv("MAX_ATTEMPTS", value)

    with pytest.raises(ValidationError):
        Settings(_env_file=None)


def test_invalid_min_relevant_chunks_raises_validation_error(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """min_relevant_chunks below 1 should fail validation."""

    _clear_settings_env(monkeypatch)
    monkeypatch.setenv("MIN_RELEVANT_CHUNKS", "0")

    with pytest.raises(ValidationError):
        Settings(_env_file=None)
