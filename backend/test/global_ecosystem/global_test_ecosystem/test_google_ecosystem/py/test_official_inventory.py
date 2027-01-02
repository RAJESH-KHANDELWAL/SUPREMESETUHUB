import json
from pathlib import Path

from backend.global_ecosystem.google_ecosystem import catalog
from backend.global_ecosystem.google_ecosystem.manager import get_manager
from backend.global_ecosystem.google_ecosystem.official_inventory import get_official_inventory


def test_google_official_inventory_keeps_source_counts_separate():
    inventory = get_official_inventory()
    source_ids = {item["source_id"] for item in inventory["sources"]}
    assert {
        "consumer_products",
        "google_cloud_quick_reference",
        "google_cloud_products",
        "developer_products",
        "workspace_developer_products",
        "google_api_discovery",
    } <= source_ids
    assert inventory["single_official_global_total"] is None


def test_google_provider_manager_reports_existing_namespaces_without_claiming_live_access():
    status = get_manager().status()
    assert status["provider"] == "Google"
    root = Path(catalog.__file__).parent
    groups = get_manager().classification()
    products = catalog.GOOGLE_PRODUCT_ECOSYSTEMS
    assert list(products) == get_manager().list_product_namespaces()
    scope = json.loads((root / "catalog_scope.json").read_text(encoding="utf-8"))
    assert status["existing_product_namespace_count"] == len(products) == scope["counts"]["existing_product_namespace_folders"]
    assert status["technical_layer_count"] == len(groups["technical_layers"]) == 7
    assert "google_cloud_ecosystem" in groups["technical_layers"]
    assert status["governance_ecosystem_count"] == len(groups["governance"]) == 2
    assert set(status["governance"]) == set(groups["governance"])
    names = list(products) + groups["technical_layers"] + groups["governance"]
    assert len(names) == len(set(names))
    assert set(names) == {p.name for p in root.glob("google_*_ecosystem") if p.is_dir()}
    assert status["live_google_api_discovery_fetched"] is False
    assert status["live_google_product_catalog_fetched"] is False

from backend.global_ecosystem.google_ecosystem.official_directory_snapshot_2026_12_04 import get_catalog as get_google_directory_snapshot


def test_google_products_directory_snapshot_covers_all_three_filters():
    catalog = get_google_directory_snapshot()
    assert catalog["source_retrieved"] == "2026-12-04"
    assert set(catalog["filters"]) == {"for_all", "for_business", "for_developers"}
    assert catalog["filters"]["for_all"]["count"] == 76
    assert catalog["filters"]["for_business"]["count"] == 27
    assert catalog["filters"]["for_developers"]["count"] == 19
    assert catalog["count"] == 109
    assert len(catalog["products"]) == len(set(catalog["products"]))
