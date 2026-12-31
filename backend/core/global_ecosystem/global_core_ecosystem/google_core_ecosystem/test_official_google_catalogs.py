from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem.official_directory_catalog import get_catalog as get_google_catalog
from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem.google_cloud_official_catalog import get_catalog as get_cloud_catalog


def test_google_official_directory_snapshot_is_unique():
    catalog = get_google_catalog()
    assert catalog["source_url"] == "https://about.google/products/"
    assert catalog["count"] == 109
    assert len(catalog["products"]) == len(set(catalog["products"]))


def test_google_cloud_official_quick_reference_snapshot():
    catalog = get_cloud_catalog()
    assert catalog["source_url"] == "https://docs.cloud.google.com/docs/product-list"
    assert catalog["source_updated"] == "2026-12-04"
    assert catalog["count"] == 181
    assert len(catalog["products"]) == len(set(catalog["products"]))
