from backend.foundation.global_ecosystem.global_foundation_ecosystem.security import (
    SecurityFoundationManager,
    get_manager,
)


def test_security_manager_contract_is_backend_scoped():
    contract = SecurityFoundationManager().contract()

    assert contract["component_key"] == "security"
    assert contract["backend_manifest_valid"] is True
    assert contract["root_contract_valid"] is True
    assert contract["implementation_operations_enabled"] is False


def test_security_manager_reports_contract_validated():
    status = get_manager().status()

    assert status["status"] == "CONTRACT_VALIDATED"
    assert status["contract"]["backend_manifest_valid"] is True
    assert status["contract"]["root_contract_valid"] is True
