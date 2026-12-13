"""Offline tests for the Google Server provider manager."""
from pathlib import Path
from . import GoogleServerEcosystem
from .manager import EXPECTED_FAMILIES, GoogleServerEcosystemManager
from .product_catalog import load_index

REQUIRED = ("README.md", "catalog_scope.json", "manager.py", "manager.php", "test_manager.py")


def test_manager_discovers_all_google_server_namespaces():
    status = GoogleServerEcosystemManager().status()
    assert status["layer"] == "SERVER"
    assert status["product_server_ecosystem_count"] == len(EXPECTED_FAMILIES)
    assert status["live_connection_verified"] is False
    assert status["cloud_resources_created"] == 0
    assert status["deployments_performed"] == 0


def test_every_discovered_server_namespace_has_required_files():
    root = Path(__file__).resolve().parent
    folders = [p for p in root.iterdir() if p.is_dir() and p.name.startswith("google_") and p.name.endswith("_server_ecosystem")]
    assert len(folders) == len(EXPECTED_FAMILIES)
    for folder in folders:
        for filename in REQUIRED:
            assert (folder / filename).is_file(), f"{folder.name} missing {filename}"


def test_family_inventory_is_path_based():
    inventory = GoogleServerEcosystemManager().list_families()
    assert inventory["expected_count"] == len(EXPECTED_FAMILIES)
    assert all(Path(item["path"]).name == item["folder"] for item in inventory["families"])


def test_manager_catalog_metrics_match_product_index():
    index = load_index()
    status = GoogleServerEcosystemManager().status()
    assert status["product_index_count"] == index["layer_package_count"]
    assert status["official_directory_match_count"] == index["official_directory_match_count"]
    assert status["technical_mapping_verified_count"] == sum(
        row["technical_mapping_status"] == "VERIFIED"
        for row in index["product_ecosystems"]
    )


def test_google_server_provider_adapter_is_safe_until_injected():
    provider = GoogleServerEcosystem()
    assert provider.provider_id == "google"
    assert provider.display_name == "Google Cloud"
    assert provider.describe()["connection_status"] == "NOT_CONFIGURED"
    assert provider.health()["external_connection"] == "NOT_ATTEMPTED"
