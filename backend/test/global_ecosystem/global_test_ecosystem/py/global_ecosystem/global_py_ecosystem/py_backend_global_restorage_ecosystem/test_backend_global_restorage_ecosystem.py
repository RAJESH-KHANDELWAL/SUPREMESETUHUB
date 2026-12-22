"""Foundation integration tests for Global RESTORAGE Ecosystem."""
from backend.foundation.global_ecosystem.global_foundation_ecosystem.restorage.global_ecosystem.global_restorage_ecosystem import get_manager

def test_global_foundation_component_is_integrated():
    health = get_manager().health()
    assert health["component_key"] == "restorage"
    assert health["healthy"] is True
    assert health["implementation_ready"] is False
    assert health["provider_operations_enabled"] is False
