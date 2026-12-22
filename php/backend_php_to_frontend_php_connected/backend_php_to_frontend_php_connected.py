from pathlib import Path


def _repo_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if all((parent / item).is_dir() for item in ("test", "backend", "frontend")):
            return parent
    raise AssertionError("Could not locate repository root")


def test_backend_php_to_frontend_php_connected():
    root = _repo_root()
    source = root / "backend/test/global_ecosystem/global_test_ecosystem"
    target = root / "frontend/test/global_ecosystem/global_test_ecosystem"
    assert source.is_dir(), f"Missing source: {source}"
    assert target.is_dir(), f"Missing target: {target}"
    assert (source / "py").is_dir(), f"Missing source py folder: {source / 'py'}"
    assert (target / "py").is_dir(), f"Missing target py folder: {target / 'py'}"
