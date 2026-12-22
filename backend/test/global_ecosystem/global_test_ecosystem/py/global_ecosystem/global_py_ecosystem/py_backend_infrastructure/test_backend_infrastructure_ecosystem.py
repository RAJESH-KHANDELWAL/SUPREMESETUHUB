"""BACKEND INFRASTRUCTURE ECOSYSTEM regression tests."""
from backend.infrastructure.manager import get_manager

def test_manager_contract():
    report = get_manager().health()
    assert report["name"] == "BACKEND INFRASTRUCTURE ECOSYSTEM"
    assert isinstance(report.get("checks"), dict)
    assert report["provider_operations_enabled"] is False
