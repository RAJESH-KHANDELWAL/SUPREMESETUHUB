"""Functional checks for Backend Global Android ecosystem."""
from pathlib import Path
from backend.android.global_ecosystem.global_android_ecosystem import get_manager

def test_global_android_manager_contract():
    manager=get_manager()
    assert manager.status()["ecosystem"]=="GLOBAL_ANDROID_ECOSYSTEM"
    assert manager.health()["healthy"] is True
    assert manager.validate({"resource_id":"android-01","platform":"android"})["valid"] is True

def test_global_android_ci_entrypoints_exist():
    root=Path.cwd(); base=root/"continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_android_ecosystem"
    assert (base/"ci_backend_global_android_ecosystem.py").is_file()
    assert (base/"ci_backend_global_android_ecosystem.php").is_file()
