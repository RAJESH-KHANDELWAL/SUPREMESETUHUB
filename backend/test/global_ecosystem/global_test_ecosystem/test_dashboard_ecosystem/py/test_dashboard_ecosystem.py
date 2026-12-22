"""Contract tests for the Backend Dashboard Ecosystem boundary."""
from pathlib import Path

from backend.dashboard.global_ecosystem.global_dashboard_ecosystem.manager import get_manager
from backend.api.dashboard import router


def test_dashboard_parent_contains_global_dashboard_package():
    package = Path("backend/dashboard/global_ecosystem/global_dashboard_ecosystem")
    assert (package / "README.md").is_file()
    assert (package / "manager.py").is_file()
    assert (package / "manager.php").is_file()


def test_dashboard_api_routes_are_registered_on_router():
    paths = {route.path for route in router.routes}
    assert {"/dashboard/", "/dashboard/summary", "/dashboard/statistics", "/dashboard/health", "/dashboard/version"} <= paths


def test_dashboard_metadata_validation_contract():
    manager = get_manager()
    result = manager.validate_dashboard({"dashboard_id": "main", "title": "Main Dashboard", "widgets": []})
    assert result["metadata_validated"] is True
    assert result["widget_count"] == 0
    assert result["live_data_connection_verified"] is False
    readiness = manager.readiness()
    assert readiness["architecture_ready"] is True
    assert readiness["runtime_ready"] is False
    assert readiness["production_ready"] is False
