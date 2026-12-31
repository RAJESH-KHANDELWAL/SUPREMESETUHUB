#!/usr/bin/env python3
"""Canonical offline regression runner for the Google Storage ecosystem."""
from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

STORAGE_ROOT = Path("backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem")
REGRESSION_TEST = Path("backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py/py_google_storage_ecosystem/test_google_storage_ecosystem.py")
CI_ROOT = Path("continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_storage_ecosystem")
BACKEND_CI_ROOT = Path("backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_storage_ecosystem")
TEST_PATHS = (
    STORAGE_ROOT / "test.py",
    STORAGE_ROOT / "test_google_cloud_storage_adapter.py",
    STORAGE_ROOT / "test_runtime_store.py",
    STORAGE_ROOT / "official_catalog" / "test.py",
    STORAGE_ROOT / "tests",
    STORAGE_ROOT / "google_official_data" / "test_manager.py",
    STORAGE_ROOT / "google_provider_storage_ecosystem" / "test_provider_storage.py",
    REGRESSION_TEST,
    Path("backend/test/test_s3_storage_adapter.py"),
    Path("backend/test/test_storage_engine.py"),
    Path("backend/test/test_storage_http_api.py"),
)

def find_repository_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / STORAGE_ROOT / "manager.py").is_file():
            return candidate
    raise FileNotFoundError("Repository root not found: Google Storage manager.py is missing")

def verify_ci_mirrors(root: Path) -> None:
    root_readme = root / CI_ROOT / "README.md"
    backend_readme = root / BACKEND_CI_ROOT / "README.md"
    root_python = root / CI_ROOT / "ci_google_storage_ecosystem.py"
    root_php = root / CI_ROOT / "ci_google_storage_ecosystem.php"
    if not root_readme.is_file() or not backend_readme.is_file() or root_readme.read_bytes() != backend_readme.read_bytes():
        raise RuntimeError(f"Google Storage CI README mirror is missing or differs: {root_readme} / {backend_readme}")
    if not root_python.is_file() or "backend" not in root_python.read_text(encoding="utf-8") or "runpy.run_path(str(runner)" not in root_python.read_text(encoding="utf-8"):
        raise RuntimeError(f"Google Storage Python compatibility wrapper does not delegate to backend runner: {root_python}")
    if not root_php.is_file() or "/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_storage_ecosystem/" not in root_php.read_text(encoding="utf-8"):
        raise RuntimeError(f"Google Storage PHP compatibility wrapper does not delegate to backend runner: {root_php}")

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install-deps", action="store_true")
    args = parser.parse_args()
    try:
        root = find_repository_root(Path(__file__).resolve().parent)
        verify_ci_mirrors(root)
    except (FileNotFoundError, RuntimeError) as exc:
        print(f"GOOGLE STORAGE CI ERROR: {exc}", file=sys.stderr)
        return 2
    missing = [str(path) for path in TEST_PATHS if not (root / path).exists()]
    if missing:
        print("GOOGLE STORAGE CI ERROR: Required tests are missing:", file=sys.stderr)
        print("\n".join(f"  - {path}" for path in missing), file=sys.stderr)
        return 2
    if args.install_deps:
        result = subprocess.run([sys.executable, "-m", "pip", "install", "-r", str(root / "backend/requirements.txt"), "pytest>=8.0,<9.0"], cwd=root, check=False)
        if result.returncode:
            return result.returncode
    command = [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *(str(path) for path in TEST_PATHS)]
    print("GOOGLE STORAGE CI: one canonical Python execution; backend runner is canonical; root entry point delegates to it")
    result = subprocess.run(command, cwd=root, check=False)
    print("GOOGLE STORAGE CI RESULT: " + ("PASS" if result.returncode == 0 else f"FAIL ({result.returncode})"))
    return result.returncode

if __name__ == "__main__":
    raise SystemExit(main())
