"""BACKEND GLOBAL FOUNDATION ECOSYSTEM regression tests."""
from backend.foundation.global_ecosystem.global_foundation_ecosystem.manager import get_manager

def test_manager_contract():
    report = get_manager().health()
    assert report["name"] == "BACKEND GLOBAL FOUNDATION ECOSYSTEM"
    assert isinstance(report.get("checks"), dict)
    assert report["expected_domain_count"] == 14
    assert report["present_domain_count"] == 14
    assert report["provider_operations_enabled"] is False
