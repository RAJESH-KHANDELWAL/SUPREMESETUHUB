"""Repository-level test entry for the backend Global Dashboard Ecosystem."""
from backend.dashboard.global_ecosystem.global_dashboard_ecosystem.catalog import get_catalog


def test_repository_global_dashboard_catalog_contract():
    catalog = get_catalog()
    assert catalog["ecosystem_id"] == "global.dashboard"
    assert catalog["live_data_connections_verified"] is False
