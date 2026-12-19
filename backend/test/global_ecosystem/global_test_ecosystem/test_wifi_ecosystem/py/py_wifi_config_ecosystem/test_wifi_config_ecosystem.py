"""Central WiFi config ecosystem regression tests, following the Google test-suite layout."""
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parents[7]
SOURCE = ROOT / "backend/config/global_ecosystem/global_config_ecosystem/global_wifi_config_ecosystem/test/py/test_contract.py"
if not SOURCE.is_file():
    raise FileNotFoundError(f"WiFi config package test source missing: {SOURCE}")
_SUITE = run_path(str(SOURCE))

def test_config_catalog_contract():
    _SUITE["test_catalog_contract_and_scaffold_status"]()

def test_config_manager_contract():
    _SUITE["test_manager_exposes_catalog_and_validates_entries"]()
