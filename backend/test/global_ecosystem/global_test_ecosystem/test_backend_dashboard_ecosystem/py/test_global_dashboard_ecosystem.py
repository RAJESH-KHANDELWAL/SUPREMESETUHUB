"""Contract tests for the Backend Global Dashboard Ecosystem."""
from backend.dashboard.global_ecosystem.global_dashboard_ecosystem.catalog import get_catalog
from backend.dashboard.global_ecosystem.global_dashboard_ecosystem.manager import get_manager


def test_global_dashboard_catalog_is_provider_neutral():
    catalog = get_catalog()
    assert catalog["ecosystem_id"] == "global.dashboard"
    assert catalog["status"] == "architecture_scaffold"
    assert catalog["live_data_connections_verified"] is False
    assert {"widgets", "charts", "tables", "kpi_views", "tenant_isolation", "role_based_access"} <= set(catalog["capabilities"])


def test_global_dashboard_rejects_invalid_records():
    manager = get_manager()
    try:
        manager.validate_dashboard({"title": "Missing ID"})
    except ValueError:
        pass
    else:
        raise AssertionError("A dashboard without dashboard_id must be rejected.")
