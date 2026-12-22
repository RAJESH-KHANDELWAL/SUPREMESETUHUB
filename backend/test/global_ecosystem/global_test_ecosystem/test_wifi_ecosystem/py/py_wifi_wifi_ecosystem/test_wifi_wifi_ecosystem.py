"""Central WiFi wifi ecosystem regression tests, following the Google test-suite layout."""
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parents[7]
SOURCE = ROOT / "backend/wifi/global_ecosystem/global_wifi_ecosystem/test/py/test_catalog.py"
if not SOURCE.is_file():
    raise FileNotFoundError(f"WiFi wifi package test source missing: {SOURCE}")
_SUITE = run_path(str(SOURCE))

def test_wifi_catalog_contract():
    _SUITE["test_wifi_catalog_has_unique_capabilities"]()

def test_wifi_manager_contract():
    _SUITE["test_wifi_catalog_does_not_claim_live_integration"]()
