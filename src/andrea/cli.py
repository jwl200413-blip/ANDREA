"""Command-line entry point for ANDREA."""

from __future__ import annotations

import argparse
import logging

from andrea import __project_name__, __version__
from andrea.config import Settings
from andrea.logging_config import configure_logging

logger = logging.getLogger(__name__)


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line argument parser."""
    parser = argparse.ArgumentParser(
        prog="andrea",
        description="ANDREA — evidence-driven market research and risk intelligence.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"{__project_name__} {__version__}",
    )
    return parser


def main() -> int:
    """Run the ANDREA command-line application."""
    build_parser().parse_args()
    settings = Settings.from_environment()
    configure_logging(settings.log_level)

    logger.info("ANDREA %s initializing in %s mode.", __version__, settings.environment)
    print(f"ANDREA {__version__}")
    print("Foundational systems initialized. Analytical modules are not yet online.")
    return 0
