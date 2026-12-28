#!/usr/bin/env python3
"""Run structural checks for the BACKEND GLOBAL DATABASE ECOSYSTEM manager."""
from pathlib import Path
import subprocess
import sys

TARGET = "backend/database/global_ecosystem/global_database_ecosystem/manager.py"
ROOT = next((p for p in Path(__file__).resolve().parents if (p / "backend/__init__.py").is_file()), None)

def main() -> int:
    if ROOT is None:
        print("Repository root not found.", file=sys.stderr)
        return 2
    target = ROOT / TARGET
    if not target.is_file():
        print(f"Required BACKEND GLOBAL DATABASE ECOSYSTEM source missing: {TARGET}", file=sys.stderr)
        return 2
    check = (
        "from backend.database.global_ecosystem.global_database_ecosystem.manager "
        "import GlobalDatabaseEcosystemManager; "
        "m = GlobalDatabaseEcosystemManager(); "
        "s = m.status(); h = m.health(); "
        "assert s['success'] and s['count'] > 0; "
        "assert h['success'] and h['registry_available']; "
        "print('BACKEND GLOBAL DATABASE ECOSYSTEM structural check: PASS')"
    )
    result = subprocess.run([sys.executable, "-c", check], cwd=ROOT, check=False)
    if result.returncode == 0:
        result = subprocess.run([sys.executable, "-m", "pytest", "-q", "backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_database_ecosystem/test_global_database_manager.py", "backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_database_ecosystem/test_global_database_registry.py"], cwd=ROOT, check=False)
    print("BACKEND GLOBAL DATABASE ECOSYSTEM PYTHON CI: " + ("PASS" if result.returncode == 0 else "FAIL"))
    return result.returncode

if __name__ == "__main__":
    raise SystemExit(main())
