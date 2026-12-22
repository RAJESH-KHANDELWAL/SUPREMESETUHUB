"""Structural and behavior tests for the Backend Global Infrastructure Operating System Ecosystem."""
from pathlib import Path
import ast

from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.operating_system import (
    OSInfrastructureManager,
    OSResource,
)
from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.operating_system.global_ecosystem.global_operating_system_ecosystem import (
    get_manager,
)


def test_operating_system_domain_structure_and_python_syntax():
    root = next((p for p in Path(__file__).resolve().parents if (p / "backend/infrastructure/manager.py").is_file()), None)
    assert root is not None, "Repository root not found."
    target = root / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/operating_system"
    assert target.is_dir(), f"Missing Operating System component directory: {target}"
    assert (target / "__init__.py").is_file(), f"Missing __init__.py: {target}"
    sources = sorted(target.rglob("*.py"))
    assert sources, f"No Python source files found: {target}"
    for source in sources:
        ast.parse(source.read_text(encoding="utf-8"), filename=str(source))


def test_operating_system_resource_contract_accepts_valid_metadata():
    resource = OSResource(resource_id="host-001", family="Linux", version="6.8", architecture="x86_64")
    result = OSInfrastructureManager.validate_resource(resource)
    assert result["valid"] is True
    assert result["resource"]["family"] == "Linux"


def test_operating_system_resource_contract_rejects_missing_identity():
    resource = OSResource(resource_id=" ", family="Linux")
    try:
        OSInfrastructureManager.validate_resource(resource)
    except ValueError as error:
        assert "resource_id" in str(error)
    else:
        raise AssertionError("Missing resource_id must be rejected")


def test_operating_system_resource_contract_rejects_missing_family():
    resource = OSResource(resource_id="host-001", family=" ")
    try:
        OSInfrastructureManager.validate_resource(resource)
    except ValueError as error:
        assert "family" in str(error)
    else:
        raise AssertionError("Missing Operating System family must be rejected")


def test_global_operating_system_ecosystem_health_is_metadata_only():
    health = get_manager().health()
    assert health["healthy"] is True, health
    assert health["implementation_status"] == "METADATA_AND_CONTRACTS"
    assert health["host_probing_enabled"] is False
    assert health["provider_operations_enabled"] is False
