"""Tests for the Infrastructure Global iOS ecosystem contract."""
from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.ios import (
    IOSInfrastructureManager,
    IOSResource,
)
from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.ios.global_ecosystem.global_ios_ecosystem import (
    get_manager,
)


def test_ios_infrastructure_resource_contract():
    resource = IOSResource(resource_id="ios-device-001", version="18")
    assert IOSInfrastructureManager.validate_resource(resource)["valid"] is True


def test_ios_global_ecosystem_health_is_structural_only():
    report = get_manager().health()
    assert report["healthy"] is True, report
    assert report["provider_operations_enabled"] is False
    assert report["device_discovery_enabled"] is False
