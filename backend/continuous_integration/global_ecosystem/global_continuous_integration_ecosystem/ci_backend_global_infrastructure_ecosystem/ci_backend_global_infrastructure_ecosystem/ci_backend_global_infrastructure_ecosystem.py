#!/usr/bin/env python3
"""Backend Global Infrastructure Ecosystem regression CI."""
from pathlib import Path
import subprocess, sys
def find_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "backend/test/test_global_infrastructure_ecosystem.py").is_file(): return parent
    raise RuntimeError("Repository root not found")
def main():
    root = find_root()
    tests = [
        "backend/test/test_global_infrastructure_ecosystem.py",
        "backend/test/test_infrastructure_domain_facades.py",
        "backend/test/test_infrastructure_modules.py",
        "backend/test/test_infrastructure_global_ecosystem_migration.py",
        "backend/test/test_backup_storage_identifier_integrity.py",
        "backend/test/test_rebackup_metadata_orchestration.py",
        "backend/test/test_global_infrastructure_core_foundation.py",
    ]
    missing = [p for p in tests if not (root / p).is_file()]
    if missing:
        print("Missing Global Infrastructure tests: " + ", ".join(missing), file=sys.stderr); return 2
    result = subprocess.run([sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *[str(root / p) for p in tests]], cwd=root)
    print("BACKEND GLOBAL INFRASTRUCTURE ECOSYSTEM CI: " + ("PASS" if result.returncode == 0 else "FAIL"))
    return result.returncode
if __name__ == "__main__": raise SystemExit(main())
