#!/usr/bin/env python3
"""Run focused offline Python regression tests for the Google ecosystems."""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
GOOGLE_REGRESSION_ROOT = Path(
    "backend/test/global_ecosystem/global_test_ecosystem/py/global_ecosystem/global_py_ecosystem"
)
TESTS = {
    "core": [
        "backend/test/test_google_core_ecosystem.py",
        str(GOOGLE_REGRESSION_ROOT / "test_google_core_ecosystem.py"),
    ],
    "api": [
        "backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/test_google_api_ecosystem.py",
        "backend/test/test_google_gemini_api_ecosystem.py",
        str(GOOGLE_REGRESSION_ROOT / "test_google_api_ecosystem.py"),
    ],
    "engine": [
        "backend/test/test_global_engine_ecosystem.py",
        "backend/test/test_global_engine_provider_hierarchy.py",
        str(GOOGLE_REGRESSION_ROOT / "test_google_engine_ecosystem.py"),
    ],
    "storage": [
        "backend/test/test_s3_storage_adapter.py",
        "backend/test/test_storage_engine.py",
        "backend/test/test_storage_http_api.py",
        str(GOOGLE_REGRESSION_ROOT / "test_google_storage_ecosystem.py"),
    ],
    "server": [
        "backend/test/test_global_server_service_types.py",
        str(GOOGLE_REGRESSION_ROOT / "test_google_server_ecosystem.py"),
    ],
    "cloud": [
        "backend/test/test_google_cloud_connection.py",
        "backend/test/test_global_cloud_package_contracts.py",
        "backend/test/test_global_cloud_provider_packages.py",
        str(GOOGLE_REGRESSION_ROOT / "test_google_cloud_ecosystem.py"),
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

    selected = list(TESTS) if args.ecosystem == "all" else (
        [] if args.ecosystem == "provider" else [args.ecosystem]
    )
    selected_provider = args.ecosystem in ("all", "provider")

    missing = [path for name in selected for path in TESTS[name] if not (ROOT / path).is_file()]
    if missing:
        print("GOOGLE ECOSYSTEM PY CI: required test files missing:", file=sys.stderr)
        print("\n".join(f" - {path}" for path in missing), file=sys.stderr)
        return 2

    if selected:
        command = [
            sys.executable, "-m", "pytest", "-q", "--import-mode=importlib",
            *(str(ROOT / path) for name in selected for path in TESTS[name]),
        ]
        print("Google Ecosystem Python suites: " + ", ".join(selected), flush=True)
        result = subprocess.run(command, cwd=ROOT, check=False)
        if result.returncode:
            print(f"GOOGLE ECOSYSTEM PY CI: FAIL ({result.returncode})", file=sys.stderr)
            return result.returncode

    if selected_provider:
        provider = ROOT / (
            "backend/continuous_integration/ci_google_ecosystem/"
            "ci_google_provider_ecosystem/ci_google_provider_ecosystem.py"
        )
        if not provider.is_file():
            print(f"Google Provider Python runner missing: {provider}", file=sys.stderr)
            return 2
        result = subprocess.run([sys.executable, str(provider)], cwd=ROOT, check=False)
        if result.returncode:
            return result.returncode

    print("GOOGLE ECOSYSTEM PY CI RESULT: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
