"""Structural smoke test for ANDROID ecosystem."""
from pathlib import Path

def test_ci_python_and_php_entrypoints_exist():
    root = Path.cwd()
    assert (root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_android_ecosystem/ci_backend_global_android_ecosystem.py").is_file()
    assert (root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_android_ecosystem/ci_backend_global_android_ecosystem.php").is_file()
