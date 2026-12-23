"""Frontend PHP to Backend PHP connection and global-test checks."""
from pathlib import Path


def repository_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / "backend").is_dir() and (parent / "frontend").is_dir():
            return parent
    raise RuntimeError("Repository root not found")


def check_connection() -> dict:
    root = repository_root()
    source = root / "frontend/php"
    target = root / "backend/php"
    missing = [str(path.relative_to(root)) for path in (source, target) if not path.is_dir()]
    return {"status": "PASS" if not missing else "FAIL", "source": "frontend/php", "target": "backend/php", "missing": missing}


def test_frontend_php_to_backend_php_connected():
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
