"""Tests for project identity and versioning."""

from andrea import __acronym__, __project_name__, __version__


def test_project_identity() -> None:
    assert __project_name__ == "ANDREA"
    assert __acronym__ == "Algorithmic Nexus for Deterministic Risk & Equity Accuracy"


def test_version_uses_four_numeric_components() -> None:
    components = __version__.split(".")
    assert len(components) == 4
    assert all(component.isdigit() for component in components)
