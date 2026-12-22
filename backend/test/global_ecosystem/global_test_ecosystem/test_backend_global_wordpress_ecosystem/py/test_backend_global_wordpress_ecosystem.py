"""Structural smoke test for WORDPRESS ecosystem."""
from pathlib import Path

def test_ci_python_and_php_entrypoints_exist():
    root = Path.cwd()
    assert (root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_wordpress_ecosystem/ci_backend_global_wordpress_ecosystem.py").is_file()
    assert (root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_wordpress_ecosystem/ci_backend_global_wordpress_ecosystem.php").is_file()
