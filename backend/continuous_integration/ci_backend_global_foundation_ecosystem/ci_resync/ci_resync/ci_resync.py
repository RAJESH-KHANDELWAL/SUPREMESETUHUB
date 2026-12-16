#!/usr/bin/env python3
"""Folder-level CI entry point for Backend Global Foundation Ecosystem."""
from pathlib import Path
import subprocess
import sys
def main() -> int:
    ci_folder = Path(__file__).resolve().parents[1].name
    if not ci_folder.startswith("ci_"):
        print(f"Unexpected CI folder: {ci_folder}", file=sys.stderr); return 2
    domain_name = ci_folder[3:]
    root = next((p for p in Path(__file__).resolve().parents if (p / "backend/test/test_backend_global_foundation_ecosystem.py").is_file()), None)
    if root is None:
        print("Repository root not found", file=sys.stderr); return 2
    domain = root / "backend/foundation/global_ecosystem/global_foundation_ecosystem" / domain_name
    if not domain.is_dir():
        print(f"Missing domain directory: {domain}", file=sys.stderr); return 2
    tests = [root / "backend/test/test_backend_global_foundation_ecosystem.py", root / "backend/test/test_frontend_global_foundation_ecosystem.py"]
    missing = [str(p) for p in tests if not p.is_file()]
    if missing:
        print("Missing regression tests: " + ", ".join(missing), file=sys.stderr); return 2
    result = subprocess.run([sys.executable, "-m", "pytest", "-q", *map(str, tests)], cwd=root)
    print(f"BACKEND GLOBAL FOUNDATION ECOSYSTEM / {domain_name.upper()} CI: " + ("PASS" if result.returncode == 0 else "FAIL"))
    return result.returncode
if __name__ == "__main__":
    raise SystemExit(main())
