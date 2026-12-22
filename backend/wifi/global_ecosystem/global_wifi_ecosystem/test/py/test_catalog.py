"""Contract tests for the top-level Global WiFi Ecosystem."""

from pathlib import Path
import importlib
import sys

PACKAGE_ROOT = Path(__file__).resolve().parents[2]
REPOSITORY_ROOT = next(parent for parent in PACKAGE_ROOT.parents if (parent / "backend").is_dir())
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

# Keep the direct catalog import for the existing standalone catalog checks.
if str(PACKAGE_ROOT) not in sys.path:
    sys.path.insert(0, str(PACKAGE_ROOT))
from catalog import CAPABILITIES, get_catalog

PACKAGE = "backend.wifi.global_ecosystem.global_wifi_ecosystem"


def test_wifi_catalog_has_unique_capabilities():
    assert CAPABILITIES
    assert len(CAPABILITIES) == len(set(CAPABILITIES))


def test_wifi_catalog_does_not_claim_live_integration():
    catalog = get_catalog()
    assert catalog["status"] == "architecture_scaffold"
    assert catalog["live_integration_verified"] is False


def test_wifi_manager_imports_as_a_package_and_exposes_catalog():
    manager_module = importlib.import_module(f"{PACKAGE}.manager")
    manager = manager_module.WiFiEcosystemManager()
    assert manager.catalog()["ecosystem_id"] == "wifi.global_wifi"
    assert manager.supports("discovery") is True
    assert manager.supports("not_a_real_wifi_capability") is False
    assert manager.supports("") is False
