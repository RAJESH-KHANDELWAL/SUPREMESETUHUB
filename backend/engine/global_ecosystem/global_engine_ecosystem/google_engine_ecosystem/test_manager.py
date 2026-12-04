"""Offline checks for the Google Engine provider manager."""
from pathlib import Path

from .catalog import CHILD_ECOSYSTEMS
from .manager import GoogleEngineEcosystemManager


def test_engine_manager_reports_catalog_without_claiming_live_execution():
    status = GoogleEngineEcosystemManager().status()
    assert status["layer"] == "ENGINE"
    assert status["child_ecosystem_count"] == len(CHILD_ECOSYSTEMS)
    assert status["live_connection_verified"] is False
    assert status["remote_workloads_executed"] == 0


def test_python_and_php_provider_entry_points_exist():
    root = Path(__file__).resolve().parent
    assert (root / "manager.py").is_file()
    assert (root / "manager.php").is_file()
