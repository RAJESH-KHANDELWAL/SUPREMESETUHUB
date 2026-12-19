"""Contract tests for Global WiFi Provider Ecosystem."""

import importlib
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[2]
REPOSITORY_ROOT = next(parent for parent in PACKAGE_ROOT.parents if (parent / "backend").is_dir())
import sys
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

PACKAGE = "backend.provider.global_ecosystem.global_provider_ecosystem.global_wifi_provider_ecosystem"


def test_catalog_contract_and_scaffold_status():
    catalog_module = importlib.import_module(f"{PACKAGE}.catalog")
    catalog = catalog_module.get_catalog()
    entries = catalog.get("providers", catalog.get("capabilities"))
    assert catalog["ecosystem_id"] == "provider.global_wifi"
    assert catalog["name"] == "Global WiFi Provider Ecosystem"
    assert catalog["path"] == "backend/provider/global_ecosystem/global_provider_ecosystem/global_wifi_provider_ecosystem"
    assert catalog["status"] == "architecture_scaffold"
    assert catalog["live_integration_verified"] is False
    assert entries
    assert len(entries) == len(set(entries))


def test_manager_exposes_catalog_and_validates_entries():
    manager_module = importlib.import_module(f"{PACKAGE}.manager")
    manager = manager_module.WiFiProviderManager()
    assert manager.catalog()["ecosystem_id"] == "provider.global_wifi"
    checker = getattr(manager, "is_listed")
    assert checker("android") is True
    assert checker("not_a_real_wifi_capability") is False
    assert checker("") is False
