"""Functional tests for the Backend Global OS Infrastructure Ecosystem."""
from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.os import (
    OSInfrastructureManager,
    OSResource,
)
from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.os.global_ecosystem.global_os_ecosystem import (
    get_manager,
)


def test_os_domain_manager_and_ecosystem_are_wired():
    component = OSInfrastructureManager()
    resource = OSResource(resource_id="os-test-01", family="Linux", version="test")
    assert component.validate_resource(resource)["valid"] is True
    assert component.status()["domain"] == "os"
    ecosystem = get_manager()
    assert ecosystem.status()["ecosystem"] == "GLOBAL_OS_ECOSYSTEM"
    assert ecosystem.health()["healthy"] is True


def test_os_resource_requires_family():
    resource = OSResource(resource_id="missing-family", family=" ")
    try:
        OSInfrastructureManager.validate_resource(resource)
    except ValueError as error:
        assert "OS family is required" in str(error)
    else:
        raise AssertionError("OS family must be required")
