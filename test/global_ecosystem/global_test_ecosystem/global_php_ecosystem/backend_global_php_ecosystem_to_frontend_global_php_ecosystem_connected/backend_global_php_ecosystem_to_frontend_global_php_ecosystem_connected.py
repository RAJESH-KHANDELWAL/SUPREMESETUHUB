from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[5]
SOURCE = REPO_ROOT / "backend/test/global_ecosystem/global_test_ecosystem/global_php_ecosystem"
TARGET = REPO_ROOT / "frontend/test/global_ecosystem/global_test_ecosystem/global_php_ecosystem"


def test_backend_global_php_ecosystem_to_frontend_global_php_ecosystem_connected():
    assert SOURCE.is_dir(), f"Missing source ecosystem: {SOURCE}"
    assert TARGET.is_dir(), f"Missing target ecosystem: {TARGET}"
