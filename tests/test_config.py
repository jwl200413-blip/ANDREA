"""Tests for environment configuration."""

import pytest

from andrea.config import Settings


def test_settings_use_safe_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("ANDREA_ENV", raising=False)
    monkeypatch.delenv("ANDREA_LOG_LEVEL", raising=False)

    settings = Settings.from_environment()

    assert settings.environment == "development"
    assert settings.log_level == "INFO"


def test_settings_normalize_environment_values(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("ANDREA_ENV", "Testing")
    monkeypatch.setenv("ANDREA_LOG_LEVEL", "debug")

    settings = Settings.from_environment()

    assert settings.environment == "testing"
    assert settings.log_level == "DEBUG"


def test_settings_reject_invalid_log_level(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("ANDREA_LOG_LEVEL", "LOUD")

    with pytest.raises(ValueError, match="Invalid ANDREA_LOG_LEVEL"):
        Settings.from_environment()
