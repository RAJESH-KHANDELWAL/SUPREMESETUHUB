"""Offline integrity tests for the Google Cloud catalogue."""
from pathlib import Path
from .catalog import load_catalog, list_categories, list_products
from .manager import GoogleCloudEcosystemManager

ROOT = Path(__file__).resolve().parent

def test_catalog_counts_and_unique_product_ids():
    catalog = load_catalog()
    products = list_products()
    assert catalog["product_count"] == len(products)
    assert catalog["category_count"] == len(list_categories())
    assert len({item["id"] for item in products}) == len(products)

def test_each_category_has_a_manager_and_catalog():
    for category in list_categories():
        path = ROOT / "categories" / category["id"]
        assert (path / "README.md").is_file()
        assert (path / "catalog.json").is_file()
        assert (path / "manager.py").is_file()
        assert (path / "manager.php").is_file()
        assert (path / "test_manager.py").is_file()

def test_each_product_has_a_source_scope_record():
    for product in list_products():
        path = ROOT / "categories" / product["category"] / product["id"]
        assert (path / "README.md").is_file()
        assert (path / "catalog_scope.json").is_file()

def test_manager_does_not_claim_live_cloud_access():
    status = GoogleCloudEcosystemManager().status()
    assert status["live_connection_verified"] is False
    assert status["credentials_configured"] is False
    assert status["resources_provisioned"] is False
    assert status["provisioning_enabled"] is False

def test_product_lookup_and_category_filter():
    manager = GoogleCloudEcosystemManager()
    first = manager.list_products()[0]
    assert manager.get_product(first["product_id"]) == first
    filtered = manager.list_products(first["category"])
    assert filtered
    assert all(product["category"] == first["category"] for product in filtered)
