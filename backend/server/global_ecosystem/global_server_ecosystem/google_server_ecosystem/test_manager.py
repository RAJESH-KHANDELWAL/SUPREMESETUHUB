"""Offline tests for the Google Server provider manager."""
from pathlib import Path

from .manager import EXPECTED_FAMILIES, GoogleServerEcosystemManager


def test_expected_server_families_are_unique():
    assert len(EXPECTED_FAMILIES) == len(set(EXPECTED_FAMILIES))


def test_manager_reports_metadata_without_claiming_live_access():
    status = GoogleServerEcosystemManager().status()
    assert status["layer"] == "SERVER"
    assert status["live_connection_verified"] is False
    assert status["cloud_resources_created"] == 0
    assert status["deployments_performed"] == 0


def test_family_inventory_is_path_based():
    inventory = GoogleServerEcosystemManager().list_families()
    assert inventory["expected_count"] == len(EXPECTED_FAMILIES)
    assert all(Path(item["path"]).name == item["folder"] for item in inventory["families"])
