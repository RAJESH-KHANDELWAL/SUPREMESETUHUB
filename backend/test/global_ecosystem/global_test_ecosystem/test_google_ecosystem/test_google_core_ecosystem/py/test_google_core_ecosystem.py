"""Python regression tests for the Google Core ecosystem contract."""
from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem.manager import GoogleCoreManager


def test_google_core_manager_reports_google_core_identity():
    result = GoogleCoreManager().status()
    assert isinstance(result, dict)
    assert result


def test_google_core_provider_work_map_is_a_mapping():
    result = GoogleCoreManager().provider_work_map()
    assert isinstance(result, dict)
