"""Central WiFi core ecosystem regression tests, following the Google test-suite layout."""
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parents[7]
SOURCE = ROOT / "backend/core/global_ecosystem/global_core_ecosystem/global_wifi_core_ecosystem/test/py/test_contract.py"
if not SOURCE.is_file():
    raise FileNotFoundError(f"WiFi core package test source missing: {SOURCE}")
_SUITE = run_path(str(SOURCE))

def test_core_catalog_contract():
    _SUITE["test_catalog_contract_and_scaffold_status"]()

def test_core_manager_contract():
    _SUITE["test_manager_exposes_catalog_and_validates_entries"]()
