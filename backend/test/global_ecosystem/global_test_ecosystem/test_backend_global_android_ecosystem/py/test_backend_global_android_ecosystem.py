"""Functional tests for Backend Global Android and infrastructure integration."""
from pathlib import Path
from backend.android.global_ecosystem.global_android_ecosystem import get_manager
from backend.android import BackendAndroidEcosystemManager
from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.android import AndroidInfrastructureManager, AndroidResource

def test_android_domain_and_global_managers_are_wired():
    assert BackendAndroidEcosystemManager().status()["status"]=="STRUCTURE_READY"
    ecosystem=get_manager()
    assert ecosystem.status()["ecosystem"]=="GLOBAL_ANDROID_ECOSYSTEM"
    assert ecosystem.health()["healthy"] is True
    assert ecosystem.validate({"resource_id":"android-01","platform":"android"})["valid"] is True

def test_android_infrastructure_contract_remains_available():
    manager=AndroidInfrastructureManager()
    assert manager.validate_resource(AndroidResource(resource_id="android-test-01",api_level=35))["valid"] is True

def test_ci_entrypoints_exist():
    root=Path.cwd(); base=root/"backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_android_ecosystem/ci_backend_global_android_ecosystem"
    assert (base/"ci_backend_global_android_ecosystem.py").is_file()
    assert (base/"ci_backend_global_android_ecosystem.php").is_file()
