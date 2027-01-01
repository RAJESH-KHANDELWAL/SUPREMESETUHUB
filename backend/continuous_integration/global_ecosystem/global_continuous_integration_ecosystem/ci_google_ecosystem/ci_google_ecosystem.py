#!/usr/bin/env python3
"""Run central Google ecosystem regression tests by category."""
from __future__ import annotations
import argparse
import runpy
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
TEST_ROOT = ROOT / "backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py"
PROVIDER_RUNNER = ROOT / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_provider_ecosystem/ci_google_provider_ecosystem.py"
CATEGORIES = ("core", "api", "engine", "provider", "storage", "server", "cloud", "database", "config", "integration", "dns", "monitoring", "model")
NEW_ECOSYSTEMS = ("config", "integration", "dns", "monitoring", "model")
TESTS = {
    name: [f"backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py/py_google_{name}_ecosystem/test_google_{name}_ecosystem.py"]
    for name in CATEGORIES
}
TESTS["storage"] += ["backend/test/test_s3_storage_adapter.py", "backend/test/test_storage_engine.py", "backend/test/test_storage_http_api.py"]
TESTS["server"] += ["backend/test/test_global_server_service_types.py"]
TESTS["cloud"] += ["backend/test/test_google_cloud_connection.py", "backend/test/test_global_cloud_package_contracts.py", "backend/test/test_global_cloud_provider_packages.py"]
TESTS["database"] += ["backend/test/test_database_core_ecosystem.py", "backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_database_ecosystem/test_global_database_ecosystem_contracts.py"]

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ecosystem", choices=(*CATEGORIES, "configuration", "google", "new", "all"), nargs="?", default="all")
    selected_arg = parser.parse_args().ecosystem
    if selected_arg == "configuration":
        selected_arg = "config"
    if selected_arg in ("all", "google"):
        suite = runpy.run_path(str(TEST_ROOT / "py_google_ecosystem.py"))
        tests = suite["suite_files"]()
        for category in CATEGORIES:
            required = ROOT / TESTS[category][0]
            if required not in tests:
                tests.append(required)
        selected = ["all 13 Google categories + central contracts"]
        run_provider = True
    elif selected_arg == "new":
        selected = list(NEW_ECOSYSTEMS)
        tests = [ROOT / path for name in selected for path in TESTS[name]]
        run_provider = False
    else:
        selected = [selected_arg]
        tests = [ROOT / path for path in TESTS[selected_arg]]
        run_provider = selected_arg == "provider"
    if not tests:
        print("GOOGLE ECOSYSTEM CI: no central Python test files found", file=sys.stderr)
        return 2
    missing = [str(path) for path in tests if not path.is_file()]
    if missing:
        print("GOOGLE ECOSYSTEM CI: required test files missing:", file=sys.stderr)
        print("\n".join(f" - {path}" for path in missing), file=sys.stderr)
        return 2
    print("Google test suites selected: " + ", ".join(selected), flush=True)
    result = subprocess.run([sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *(str(path) for path in tests)], cwd=ROOT, check=False)
    if result.returncode:
        print(f"GOOGLE ECOSYSTEM CI: FAIL ({result.returncode})", file=sys.stderr)
        return result.returncode
    if run_provider:
        if not PROVIDER_RUNNER.is_file():
            print(f"Google Provider CI runner missing: {PROVIDER_RUNNER}", file=sys.stderr)
            return 2
        result = subprocess.run([sys.executable, str(PROVIDER_RUNNER)], cwd=ROOT, check=False)
        if result.returncode:
            return result.returncode
    print("GOOGLE ECOSYSTEM CI: PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
