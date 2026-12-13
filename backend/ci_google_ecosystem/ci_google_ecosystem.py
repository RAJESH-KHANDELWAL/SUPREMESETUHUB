#!/usr/bin/env python3
"""Run focused offline regression tests for all Google ecosystems."""
from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEST_ROOT = ROOT / "backend/test/test_google_ecosystem/py"
SERVER_PACKAGE = ROOT / "backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem"
SERVER_ADAPTER_PACKAGE = ROOT / "backend/server/global_ecosystem/global_server_ecosystem/google_server_server_ecosystem"
SERVER_PACKAGE_TESTS = sorted({
    path for package in (SERVER_PACKAGE, SERVER_ADAPTER_PACKAGE)
    if package.is_dir()
    for path in package.rglob("test*.py")
    if "__pycache__" not in path.parts
})
TESTS = {
    "google": [str(path.relative_to(ROOT)) for path in sorted(TEST_ROOT.glob("test_*.py"))],
    "core": ["backend/test/test_google_core_ecosystem.py"],
    "api": [
        "backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/test_google_api_ecosystem.py",
        "backend/test/test_google_gemini_api_ecosystem.py",
    ],
    "engine": [
        "backend/test/test_global_engine_ecosystem.py",
        "backend/test/test_global_engine_provider_hierarchy.py",
    ],
    "storage": [
        "backend/test/test_s3_storage_adapter.py",
        "backend/test/test_storage_engine.py",
        "backend/test/test_storage_http_api.py",
    ],
    "server": [
        "backend/test/test_global_server_service_types.py",
        "backend/server/global_ecosystem/global_server_ecosystem/test_provider_ecosystems.py",
        *[str(path.relative_to(ROOT)) for path in SERVER_PACKAGE_TESTS],
    ],
    "cloud": [
        "backend/test/test_google_cloud_connection.py",
        "backend/test/test_global_cloud_package_contracts.py",
        "backend/test/test_global_cloud_provider_packages.py",
        "backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud_ecosystem/test_manager.py",
        "backend/test/test_google_cloud_structure_audit.py",
    ],
    "database": [
        "backend/test/test_database_core_ecosystem.py",
        "backend/test/test_global_database_ecosystem_contracts.py",
    ],
}

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ecosystem", choices=(*TESTS, "provider", "all"), nargs="?", default="all")
    args = parser.parse_args()
    selected = list(TESTS) if args.ecosystem == "all" else ([] if args.ecosystem == "provider" else [args.ecosystem])
    selected_provider = args.ecosystem in ("all", "provider")
    missing = [path for name in selected for path in TESTS[name] if not (ROOT / path).is_file()]
    if args.ecosystem == "google" and not TESTS["google"]:
        missing.append("backend/test/test_google_ecosystem/py/test_*.py (no tests discovered)")
    if args.ecosystem == "server" and not SERVER_PACKAGE_TESTS:
        missing.append("Google SERVER package test*.py files (no tests discovered)")
    if missing:
        print("GOOGLE ECOSYSTEM CI: required test files missing:", file=sys.stderr)
        print("\n".join(f" - {path}" for path in missing), file=sys.stderr)
        return 2
    if selected:
        command = [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib",
                   *(str(ROOT / path) for name in selected for path in TESTS[name])]
        print("Google ecosystems selected: " + ", ".join(selected), flush=True)
        result = subprocess.run(command, cwd=ROOT, check=False)
        if result.returncode:
            print(f"GOOGLE ECOSYSTEM CI: FAIL ({result.returncode})", file=sys.stderr)
            return result.returncode
    if selected_provider:
        provider = ROOT / "backend/ci_google_ecosystem/ci_google_provider_ecosystem/ci_google_provider_ecosystem.py"
        if not provider.is_file():
            print(f"Google Provider CI runner missing: {provider}", file=sys.stderr)
            return 2
        result = subprocess.run([sys.executable, str(provider)], cwd=ROOT, check=False)
        if result.returncode:
            return result.returncode
    print("GOOGLE ECOSYSTEM CI: PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
