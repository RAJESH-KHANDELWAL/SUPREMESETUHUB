#!/usr/bin/env python3
"""Run focused offline regression tests for the Google CORE, API, ENGINE, STORAGE, SERVER, CLOUD and DATABASE ecosystems."""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TESTS = {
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
    "server": ["backend/test/test_global_server_service_types.py"],
    "cloud": [
        "backend/test/test_google_cloud_connection.py",
        "backend/test/test_global_cloud_package_contracts.py",
        "backend/test/test_global_cloud_provider_packages.py",
    ],
    "database": [
        "backend/test/test_database_core_ecosystem.py",
        "backend/test/test_global_database_ecosystem_contracts.py",
    ],
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ecosystem", choices=(*TESTS, "all"), nargs="?", default="all")
    args = parser.parse_args()
    selected = list(TESTS) if args.ecosystem == "all" else [args.ecosystem]
    missing = [
        path for name in selected for path in TESTS[name]
        if not (ROOT / path).is_file()
    ]
    if missing:
        print("GOOGLE ECOSYSTEM CI: required test files missing:", file=sys.stderr)
        print("\n".join(f" - {path}" for path in missing), file=sys.stderr)
        return 2
    command = [
        sys.executable, "-m", "pytest", "-q", "--import-mode=importlib",
        *(str(ROOT / path) for name in selected for path in TESTS[name]),
    ]
    print("Google ecosystems selected: " + ", ".join(selected), flush=True)
    result = subprocess.run(command, cwd=ROOT, check=False)
    print("GOOGLE ECOSYSTEM CI: " + ("PASS" if result.returncode == 0 else f"FAIL ({result.returncode})"))
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
