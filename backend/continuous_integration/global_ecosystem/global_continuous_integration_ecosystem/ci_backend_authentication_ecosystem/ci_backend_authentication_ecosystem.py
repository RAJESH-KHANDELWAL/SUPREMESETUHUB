#!/usr/bin/env python3
"""Backend authentication CI entrypoint; delegate to the canonical global CI."""
from pathlib import Path
import subprocess
import sys


def main() -> int:
    target = Path(__file__).resolve().parent.parent / "ci_backend_global_authentication_ecosystem" / "ci_backend_global_authentication_ecosystem.py"
    if not target.is_file():
        print("Global authentication CI not found", file=sys.stderr)
        return 2
    root = next((p for p in Path(__file__).resolve().parents if (p / "backend/authentication/__init__.py").is_file()), None)
    if root is None:
        return 2
    tests = root / "backend/test/global_ecosystem/global_test_ecosystem/test_backend_authentication_ecosystem"
    result = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", str(tests), "-p", "test_*.py", "-v"], cwd=root)
    if result.returncode:
        return result.returncode
    return subprocess.run([sys.executable, str(target)], cwd=root).returncode


if __name__ == "__main__":
    raise SystemExit(main())
