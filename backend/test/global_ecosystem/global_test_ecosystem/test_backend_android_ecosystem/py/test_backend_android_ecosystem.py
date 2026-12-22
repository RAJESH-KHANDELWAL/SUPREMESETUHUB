"""Functional checks for Backend Android ecosystem."""
from pathlib import Path
from backend.android import BackendAndroidEcosystemManager, get_manager

def test_backend_android_manager_contract():
    manager=BackendAndroidEcosystemManager()
    assert manager.status()["platform"]=="android"
    assert manager.validate({"resource_id":"device-01","platform":"android"})["valid"] is True
    assert get_manager().status()["status"]=="STRUCTURE_READY"

def test_android_ci_entrypoints_exist():
    root=Path.cwd(); base=root/"backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_android/ci_backend_android"
    assert (base/"ci_backend_android.py").is_file()
    assert (base/"ci_backend_android.php").is_file()
