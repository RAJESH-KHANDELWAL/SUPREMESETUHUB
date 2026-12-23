"""Frontend PY to Backend PY connection and global-test checks."""
from pathlib import Path


def repository_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / "backend").is_dir() and (parent / "frontend").is_dir():
            return parent
    raise RuntimeError("Repository root not found")


def check_connection() -> dict:
    root = repository_root()
    source = root / "frontend/py"
    target = root / "backend/py"
    missing = [str(path.relative_to(root)) for path in (source, target) if not path.is_dir()]
    return {"status": "PASS" if not missing else "FAIL", "source": "frontend/py", "target": "backend/py", "missing": missing}


def test_frontend_py_to_backend_py_connected():
    """Retain the existing global test ecosystem assertions."""
    root = repository_root()
    source = root / "frontend/test/global_ecosystem/global_test_ecosystem"
    target = root / "backend/test/global_ecosystem/global_test_ecosystem"
    assert source.is_dir(), f"Missing source: {source}"
    assert target.is_dir(), f"Missing target: {target}"
    assert (source / "py").is_dir(), f"Missing source py folder: {source / 'py'}"
    assert (target / "py").is_dir(), f"Missing target py folder: {target / 'py'}"


if __name__ == "__main__":
    result = check_connection()
    print(result)
    raise SystemExit(0 if result["status"] == "PASS" else 1)
