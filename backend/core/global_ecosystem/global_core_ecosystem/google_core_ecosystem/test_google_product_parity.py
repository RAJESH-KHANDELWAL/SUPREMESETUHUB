"""Parity and structural contract tests for all Google Core/API products."""
from __future__ import annotations
import importlib.util
import json
from pathlib import Path

CORE_ROOT = Path(__file__).resolve().parent
API_ROOT = CORE_ROOT.parents[3] / "api" / "global_ecosystem" / "global_api_ecosystem" / "google_api_ecosystem"


def test_core_and_api_have_identical_129_product_inventory_and_managers():
    inventory = json.loads((CORE_ROOT / "product_ecosystem_index.json").read_text(encoding="utf-8"))["product_ecosystems"]
    catalog_spec = importlib.util.spec_from_file_location("google_api_product_catalog", API_ROOT / "product_catalog.py")
    catalog = importlib.util.module_from_spec(catalog_spec)
    catalog_spec.loader.exec_module(catalog)
    products = catalog.GOOGLE_API_PRODUCTS
    assert len(inventory) == len(products) == 129
    assert {x["product_id"] for x in inventory} == {x["product_id"] for x in products}
    by_id = {row["product_id"]: row for row in products}
    assert len(by_id) == len(products)
    for item in inventory:
        core_folder = Path(item["core_path"])
        # Core naming can evolve independently of stable API transport paths.
        api = by_id[item["product_id"]]
        assert core_folder.name == api["core_folder"]
        assert CORE_ROOT.parents[4] / core_folder == CORE_ROOT / core_folder.name
        api_folder = api["api_folder"]
        core_dir = CORE_ROOT / core_folder.name
        api_dir = API_ROOT / api_folder
        assert (core_dir / "manager.py").is_file(), item["product_id"]
        assert (core_dir / "manager.php").is_file(), item["product_id"]
        assert (api_dir / "manager.py").is_file(), item["product_id"]
        assert (api_dir / "manager.php").is_file(), item["product_id"]


def test_api_catalog_does_not_claim_unverified_apis_or_live_connections():
    catalog_spec = importlib.util.spec_from_file_location("google_api_product_catalog", API_ROOT / "product_catalog.py")
    catalog = importlib.util.module_from_spec(catalog_spec)
    catalog_spec.loader.exec_module(catalog)
    for item in catalog.GOOGLE_API_PRODUCTS:
        assert item["live_connection_verified"] is False
        assert item["api_status"] in {"NOT_VERIFIED", "NO_OFFICIAL_API_RECORDED"}


def test_provider_managers_report_equal_129_product_coverage():
    from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem.manager import get_manager as get_core_manager
    from backend.api.global_ecosystem.global_api_ecosystem.google_api_ecosystem.manager import get_manager as get_api_manager

    assert get_core_manager().status()["product_count"] == 129
    assert get_api_manager().status()["product_count"] == 129
