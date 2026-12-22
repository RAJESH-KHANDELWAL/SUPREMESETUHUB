"""Functional tests for the Backend Global OS Ecosystem."""
from pathlib import Path
from backend.os import BackendOSEcosystemManager
from backend.os.global_ecosystem.global_os_ecosystem import GlobalOSEcosystemManager, get_manager
from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.os import OSInfrastructureManager, OSResource

def test_backend_os_and_global_os_managers_are_wired():
    base=BackendOSEcosystemManager()
    assert base.status()["status"]=="STRUCTURE_READY"
    assert base.validate({"family":"Linux","version":"test"})["family"]=="linux"
    ecosystem=GlobalOSEcosystemManager()
    assert ecosystem.status()["ecosystem"]=="GLOBAL_OS_ECOSYSTEM"
    assert ecosystem.health()["healthy"] is True
    assert get_manager().status()["status"]=="STRUCTURE_READY"

def test_os_infrastructure_contract_remains_available():
    manager=OSInfrastructureManager()
    resource=OSResource(resource_id="os-test-01",family="Linux",version="test")
    assert manager.validate_resource(resource)["valid"] is True

def test_os_ci_entrypoints_exist():
    root=Path.cwd()
    for base in ("continuous_integration","backend/continuous_integration"):
        folder=root/base/"global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_os_ecosystem/ci_backend_global_os_ecosystem"
        assert (folder/"ci_backend_global_os_ecosystem.py").is_file()
        assert (folder/"ci_backend_global_os_ecosystem.php").is_file()
