"""Tests for GitHub's official product and feature inventory discovery."""
from ..manager import get_manager
from ..official_product_catalog import (
    list_official_products, get_official_product, list_official_features,
)

def test_official_product_catalog_has_unique_slugs():
    items = list_official_products()
    slugs = [item["slug"] for item in items]
    assert len(items) >= 20
    assert len(slugs) == len(set(slugs))
    assert all(item["docs_url"].startswith(("https://github.com/", "https://docs.github.com/", "https://cli.github.com/", "https://education.github.com/")) for item in items)

def test_product_lookup_is_case_insensitive():
    assert get_official_product("COPILOT")["name"] == "GitHub Copilot"

def test_feature_groups_match_official_lifecycle_sections():
    groups = {item["group"] for item in list_official_features()}
    assert {"plan", "code", "review", "secure", "ship"}.issubset(groups)

def test_core_manager_exposes_official_product_and_feature_discovery():
    manager = get_manager()
    assert len(manager.list_official_products()) >= 20
    assert manager.get_official_product("copilot") is not None
    assert manager.get_official_feature("code_scanning") is not None
    assert manager.official_product_summary()["runtime_verified"] is False

def test_products_are_not_live_verified():
    assert all(item["status"] == "DOCUMENTED_NOT_RUNTIME_VERIFIED" for item in list_official_products())
