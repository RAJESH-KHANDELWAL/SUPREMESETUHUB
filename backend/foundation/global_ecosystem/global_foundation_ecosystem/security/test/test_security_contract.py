from backend.foundation.global_ecosystem.global_foundation_ecosystem.security import (
    SecurityFoundationManager,
    get_manager,
)


def test_security_manager_contract_is_backend_scoped():
    manager = SecurityFoundationManager()
    contract = manager.contract()

    assert contract["layer"] == "backend"
    assert contract["component_key"] == "security"
    assert contract["implementation_operations_enabled"] is False


def test_security_manager_reports_contract_ready():
    status = get_manager().status()

    assert status["status"] == "CONTRACT_READY"
    assert status["contract"]["layer"] == "backend"
