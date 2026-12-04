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
    assert status["existing_product_namespace_count"] == 129
    assert status["live_google_api_discovery_fetched"] is False
    assert status["live_google_product_catalog_fetched"] is False
