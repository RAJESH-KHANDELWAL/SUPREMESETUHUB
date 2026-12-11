"""Contract tests for the top-level Google ecosystem package."""
from pathlib import Path
from backend.global_ecosystem.google_ecosystem.manager import get_manager


def test_google_ecosystem_root_manager_identity_and_paths():
    manager = get_manager()
    status = manager.status()
    assert status["success"] is True
    assert status["provider"] == "Google"
    assert status["ecosystem"] == "GOOGLE ECOSYSTEM"
    assert status["root_path"] == "backend/global_ecosystem/google_ecosystem"


def test_google_ecosystem_manager_exposes_inventory_and_product_namespaces():
    manager = get_manager()
    inventory = manager.official_inventory()
    namespaces = manager.list_product_namespaces()
    assert inventory["provider"] == "Google"
    assert inventory["single_official_global_total"] is None
    assert len(namespaces) == manager.status()["existing_product_namespace_count"]
    assert namespaces
    assert all(name.startswith("google_") and name.endswith("_ecosystem") for name in namespaces)
    package_root = Path(__file__).resolve().parents[2] / "global_ecosystem/google_ecosystem"
    assert all((package_root / name).is_dir() for name in namespaces)
    assert len(namespaces) == len(set(namespaces))


def test_google_ecosystem_does_not_claim_live_provider_access_by_default():
    status = get_manager().status()
    assert status["live_google_api_discovery_fetched"] is False
    assert status["live_google_product_catalog_fetched"] is False
    assert status["official_source_sync_available"] is True
