from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
SOURCE = REPO_ROOT / "frontend/py/global_ecosystem/global_py_ecosystem"
TARGET = REPO_ROOT / "backend/py/global_ecosystem/global_py_ecosystem"


def test_frontend_global_py_ecosystem_to_backend_global_py_ecosystem_connected():
    assert SOURCE.is_dir(), f"Missing source ecosystem: {SOURCE}"
    assert TARGET.is_dir(), f"Missing target ecosystem: {TARGET}"
