"""BACKEND FOUNDATION regression tests."""
from backend.foundation.manager import get_manager

def test_manager_contract():
    report = get_manager().health()
    assert report["name"] == "BACKEND FOUNDATION"
    assert isinstance(report.get("checks"), dict)
    assert report["healthy"] is True
