"""Foundation integration tests for Global RECOVERY Ecosystem."""
from backend.foundation.global_ecosystem.global_foundation_ecosystem.recovery.global_ecosystem.global_recovery_ecosystem import get_manager

def test_global_foundation_component_is_integrated():
    health = get_manager().health()
    assert health["component_key"] == "recovery"
    assert health["healthy"] is True
    assert health["implementation_ready"] is False
    assert health["provider_operations_enabled"] is False
