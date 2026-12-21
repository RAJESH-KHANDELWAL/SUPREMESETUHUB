"""Repository-level test entry for the backend Dashboard Ecosystem."""
from backend.dashboard.global_ecosystem.global_dashboard_ecosystem.manager import get_manager


def test_repository_dashboard_ci_entry_contract():
    manager = get_manager()
    result = manager.validate_dashboard({"dashboard_id": "repo-check", "title": "Repository Check", "widgets": []})
    assert result["metadata_validated"] is True
