#!/usr/bin/env python3
"""Run focused offline regression tests for the Google ecosystem."""
from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
TEST_ROOT = ROOT / "backend/test/test_google_ecosystem/py"
PROVIDER_RUNNER = ROOT / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_provider_ecosystem/ci_google_provider_ecosystem.py"
NEW_ECOSYSTEMS = ("google", "config", "integration", "dns", "monitoring", "model")

TESTS = {
    "google": [str(path.relative_to(ROOT)) for path in sorted(TEST_ROOT.glob("test_*.py"))],
    "core": ["backend/test/test_google_core_ecosystem.py"],
    "api": ["backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/test_google_api_ecosystem.py", "backend/test/test_google_gemini_api_ecosystem.py"],
    "engine": ["backend/test/test_global_engine_ecosystem.py", "backend/test/test_global_engine_provider_hierarchy.py"],
    "provider": [],
    "storage": ["backend/test/test_s3_storage_adapter.py", "backend/test/test_storage_engine.py", "backend/test/test_storage_http_api.py"],
    "server": ["backend/test/test_global_server_service_types.py"],
    "cloud": ["backend/test/test_google_cloud_connection.py", "backend/test/test_global_cloud_package_contracts.py", "backend/test/test_global_cloud_provider_packages.py"],
    "database": ["backend/test/test_database_core_ecosystem.py", "backend/test/test_global_database_ecosystem_contracts.py"],
    "config": ["backend/config/global_ecosystem/global_config_ecosystem/google_config_ecosystem/test_config.py"],
    "integration": ["backend/integration/global_ecosystem/global_integration_ecosystem/google_integration_ecosystem/test_google_integration.py"],
    "dns": ["backend/dns/global_ecosystem/global_dns_ecosystem/google_dns/test_google_dns.py"],
    "monitoring": ["backend/monitoring/global_ecosystem/global_monitoring_ecosystem/google_monitoring_ecosystem/test_google_monitoring.py"],
    "model": ["backend/model/global_ecosystem/global_model_ecosystem/google_model_ecosystem/test_google_models.py"],
}

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ecosystem", choices=(*TESTS, "new", "all"), nargs="?", default="all")
    args = parser.parse_args()
    if args.ecosystem == "all":
        selected = [name for name, paths in TESTS.items() if name != "provider" and paths and all((ROOT / path).is_file() for path in paths)]
        skipped = [name for name, paths in TESTS.items() if name != "provider" and paths and not all((ROOT / path).is_file() for path in paths)]
        run_provider = True
    elif args.ecosystem == "new":
        selected = [name for name in NEW_ECOSYSTEMS if all((ROOT / path).is_file() for path in TESTS[name])]
        skipped = [name for name in NEW_ECOSYSTEMS if not all((ROOT / path).is_file() for path in TESTS[name])]
        run_provider = False
    else:
        selected = [] if args.ecosystem == "provider" else [args.ecosystem]
        skipped = []
        run_provider = args.ecosystem == "provider"
    if args.ecosystem == "google" and not TESTS["google"]:
        print("GOOGLE ECOSYSTEM CI: no top-level Python tests discovered", file=sys.stderr)
        return 2
    missing = [path for name in selected for path in TESTS[name] if not (ROOT / path).is_file()]
    if missing:
        print("GOOGLE ECOSYSTEM CI: required test files missing:", file=sys.stderr)
        print("\n".join(f" - {path}" for path in missing), file=sys.stderr)
        return 2
    if skipped:
        print("Google ecosystem suites not present on this ref (not executed): " + ", ".join(skipped), flush=True)
    if selected:
        command = [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *(str(ROOT / path) for name in selected for path in TESTS[name])]
        print("Google ecosystems selected: " + ", ".join(selected), flush=True)
        result = subprocess.run(command, cwd=ROOT, check=False)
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
