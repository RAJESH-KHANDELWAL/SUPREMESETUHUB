#!/usr/bin/env python3
"""Run BACKEND GLOBAL ENGINE ECOSYSTEM Python regression and contract tests."""
from pathlib import Path
import subprocess
import sys
TARGETS = ["backend/engine/global_ecosystem/global_engine_ecosystem/manager.py"]
TESTS = ["backend/test/test_global_engine_ecosystem.py","backend/test/test_global_engine_provider_hierarchy.py"]
ROOT = next((p for p in Path(__file__).resolve().parents if (p / "backend/__init__.py").is_file()), None)
def main() -> int:
    if ROOT is None: print("Repository root not found.", file=sys.stderr); return 2
    missing = [p for p in TARGETS + TESTS if not (ROOT / p).is_file()]
    if missing:
        for item in missing: print(f"Required source/test missing: {item}", file=sys.stderr)
        return 2
    result = subprocess.run([sys.executable, "-m", "pytest", "-q", *[str(ROOT / p) for p in TESTS]], cwd=ROOT, check=False)
    print("BACKEND GLOBAL ENGINE ECOSYSTEM PYTHON CI: " + ("PASS" if result.returncode == 0 else "FAIL"))
    return result.returncode
if __name__ == "__main__": raise SystemExit(main())
