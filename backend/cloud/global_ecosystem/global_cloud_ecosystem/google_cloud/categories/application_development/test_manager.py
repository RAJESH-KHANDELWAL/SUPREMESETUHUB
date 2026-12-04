"""Offline checks for App development category metadata."""
from .manager import load_category, list_products, status

def test_category_catalog_is_consistent():
    data = load_category()
    assert data["category_id"] == "application_development"
    assert data["product_count"] == len(list_products())
    assert status()["live_connection_verified"] is False
