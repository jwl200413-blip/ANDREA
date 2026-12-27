"""Application-wide logging configuration."""

from __future__ import annotations

import logging


def configure_logging(level: str = "INFO") -> None:
    """Configure consistent console logging for the application."""
    normalized_level = level.strip().upper()
    numeric_level = logging.getLevelName(normalized_level)

    if not isinstance(numeric_level, int):
        raise ValueError(f"Unsupported logging level: {level!r}")

    logging.basicConfig(
        level=numeric_level,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
