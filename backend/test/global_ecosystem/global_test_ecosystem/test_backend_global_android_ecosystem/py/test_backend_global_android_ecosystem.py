"""Functional tests for the Backend Global Android Infrastructure Ecosystem."""
from pathlib import Path

from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.android import (
    AndroidInfrastructureManager,
    AndroidResource,
)
from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.android.global_ecosystem.global_android_ecosystem import (
    get_manager,
)


def test_ci_python_and_php_entrypoints_exist():
    root = Path.cwd()
    assert (root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_android_ecosystem/ci_backend_global_android_ecosystem.py").is_file()
    assert (root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_android_ecosystem/ci_backend_global_android_ecosystem.php").is_file()


def test_android_domain_manager_and_ecosystem_are_wired():
    component = AndroidInfrastructureManager()
    resource = AndroidResource(resource_id="android-test-01", api_level=35)
    assert component.validate_resource(resource)["valid"] is True
    assert component.status()["domain"] == "android"
    ecosystem = get_manager()
    assert ecosystem.status()["ecosystem"] == "GLOBAL_ANDROID_ECOSYSTEM"
    assert ecosystem.health()["healthy"] is True


def test_android_resource_rejects_non_android_platform():
    resource = AndroidResource(resource_id="bad-platform", platform="iOS")
    try:
        AndroidInfrastructureManager.validate_resource(resource)
    except ValueError as error:
        assert "platform must be Android" in str(error)
    else:
        raise AssertionError("Non-Android platform must be rejected")
