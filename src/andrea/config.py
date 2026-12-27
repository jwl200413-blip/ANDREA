"""Environment-backed application configuration."""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Final

_VALID_LOG_LEVELS: Final[frozenset[str]] = frozenset(
    {"CRITICAL", "ERROR", "WARNING", "INFO", "DEBUG"}
)


@dataclass(frozen=True, slots=True)
class Settings:
    """Immutable runtime settings for ANDREA."""

    environment: str = "development"
    log_level: str = "INFO"

    @classmethod
    def from_environment(cls) -> Settings:
        """Load settings from environment variables with safe defaults."""
        environment = os.getenv("ANDREA_ENV", "development").strip().lower()
        log_level = os.getenv("ANDREA_LOG_LEVEL", "INFO").strip().upper()

        if not environment:
            raise ValueError("ANDREA_ENV cannot be empty.")

        if log_level not in _VALID_LOG_LEVELS:
            allowed = ", ".join(sorted(_VALID_LOG_LEVELS))
            raise ValueError(f"Invalid ANDREA_LOG_LEVEL {log_level!r}. Choose from: {allowed}.")

        return cls(environment=environment, log_level=log_level)
