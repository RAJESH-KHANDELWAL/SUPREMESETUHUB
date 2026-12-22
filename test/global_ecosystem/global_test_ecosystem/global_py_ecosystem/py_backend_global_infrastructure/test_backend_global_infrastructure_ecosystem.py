"""BACKEND GLOBAL INFRASTRUCTURE ECOSYSTEM regression tests."""
from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.manager import get_manager

def test_manager_contract():
    report = get_manager().health()
    assert report["name"] == "BACKEND GLOBAL INFRASTRUCTURE ECOSYSTEM"
    assert isinstance(report.get("checks"), dict)
    assert report["expected_domain_count"] > 0
    assert report["provider_operations_enabled"] is False
