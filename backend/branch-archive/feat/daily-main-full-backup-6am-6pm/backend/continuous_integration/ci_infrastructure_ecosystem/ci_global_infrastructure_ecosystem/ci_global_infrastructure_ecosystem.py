#!/usr/bin/env python3
"""Focused Infrastructure Ecosystem CI runner for SUPREMESETUHUB."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
TESTS = [
    "backend/test/test_backend_infrastructure_managers.py",
    "backend/test/test_global_infrastructure_ecosystem.py",
    "backend/test/test_frontend_infrastructure_scaffold.py",
    "backend/test/test_infrastructure_domain_facades.py",
    "backend/test/test_infrastructure_modules.py",
    "backend/test/test_infrastructure_global_ecosystem_migration.py",
    "backend/test/test_backup_storage_identifier_integrity.py",
    "backend/test/test_rebackup_metadata_orchestration.py",
    "backend/test/test_global_infrastructure_core_foundation.py"
]

def main() -> int:
    missing = [path for path in TESTS if not (ROOT / path).is_file()]
    if missing:
        print("INFRASTRUCTURE ECOSYSTEM CI missing required tests:", *missing, sep="\n - ", file=sys.stderr)
        return 2
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *[str(ROOT / p) for p in TESTS]],
        cwd=ROOT,
        check=False,
    )
    if result.returncode:
        print("INFRASTRUCTURE ECOSYSTEM CI: FAIL", file=sys.stderr)
        return result.returncode
    print("INFRASTRUCTURE ECOSYSTEM CI: PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
