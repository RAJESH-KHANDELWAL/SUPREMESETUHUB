"""Basic tests for the global OS ecosystem package."""

from manager import get_ecosystem_name


def test_ecosystem_name() -> None:
    assert get_ecosystem_name() == "GLOBAL OS ECOSYSTEM"
