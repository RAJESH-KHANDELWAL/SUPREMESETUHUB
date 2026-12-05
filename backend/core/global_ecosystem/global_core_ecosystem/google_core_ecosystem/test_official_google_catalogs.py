from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem.official_directory_catalog import (
    FILTER_COUNTS,
    PRODUCTS_BY_FILTER,
    get_catalog as get_google_catalog,
)
from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem.google_cloud_official_catalog import get_catalog as get_cloud_catalog


def test_google_official_directory_snapshot_unions_all_overlapping_filters():
    catalog = get_google_catalog()
    assert catalog["source_url"] == "https://about.google/products/"
    assert catalog["snapshot_date"] == "2026-12-04"
    assert catalog["count"] == 109
    assert len(catalog["products"]) == len(set(catalog["products"])) == 109
    assert FILTER_COUNTS == {"For all": 76, "For business": 27, "For developers": 19}
    assert {key: len(value) for key, value in PRODUCTS_BY_FILTER.items()} == FILTER_COUNTS
    assert set(catalog["products"]) == set().union(*(set(v) for v in PRODUCTS_BY_FILTER.values()))
    assert catalog["count_semantics"].startswith("Exact display-name union")


def test_google_cloud_official_quick_reference_snapshot():
    catalog = get_cloud_catalog()
    assert catalog["source_url"] == "https://docs.cloud.google.com/docs/product-list"
    assert catalog["source_updated"] == "2026-04-22"
    assert catalog["count"] == 138
    assert len(catalog["products"]) == len(set(catalog["products"]))
