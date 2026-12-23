"""Check the backend global Python ecosystem connection to the frontend global Python ecosystem."""
from pathlib import Path


def repository_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / "backend").is_dir() and (parent / "frontend").is_dir():
            return parent
    raise RuntimeError("Repository root not found")


REPO_ROOT = repository_root()
SOURCE = REPO_ROOT / "backend/py/global_ecosystem/global_py_ecosystem"
TARGET = REPO_ROOT / "frontend/py/global_ecosystem/global_py_ecosystem"


def check_connection() -> dict:
    missing = [
        str(path.relative_to(REPO_ROOT))
        for path in (SOURCE, TARGET)
        if not path.is_dir()
    ]
    return {
        "status": "PASS" if not missing else "FAIL",
        "source": "backend/py/global_ecosystem/global_py_ecosystem",
        "target": "frontend/py/global_ecosystem/global_py_ecosystem",
        "missing": missing,
    }


def test_backend_global_py_ecosystem_to_frontend_global_py_ecosystem_connected():
    result = check_connection()
    assert result["status"] == "PASS", f"Missing ecosystem directories: {result['missing']}"


if __name__ == "__main__":
    result = check_connection()
    print(result)
    raise SystemExit(0 if result["status"] == "PASS" else 1)
