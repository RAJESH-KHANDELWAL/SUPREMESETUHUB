#!/usr/bin/env python3
"""Identity CI entry point: compile identity modules and run focused identity tests."""
from pathlib import Path
import subprocess
import sys

def main() -> int:
    root = next((p for p in Path(__file__).resolve().parents if (p / "backend/identity/manager.py").is_file()), None)
    if root is None:
        print("Repository root not found (backend/identity/manager.py).", file=sys.stderr)
        return 2
    identity = root / "backend/identity"
    required = [identity / "generator.py", identity / "service.py", identity / "validator.py", root / "backend/authentication/global_ecosystem/global_authentication_ecosystem/user_management/global_ecosystem/global_user_management_ecosystem/service.py", root / "backend/api/identity.py"]
    missing = [str(path.relative_to(root)) for path in required if not path.is_file()]
    if missing:
        print("Missing identity source files: " + ", ".join(missing), file=sys.stderr)
        return 2
    compile_result = subprocess.run([sys.executable, "-m", "compileall", "-q", *map(str, required)], cwd=root)
    if compile_result.returncode:
        return compile_result.returncode
    tests = [root / "backend/test/test_identity.py", root / "backend/test/test_identity_gate.py", root / "backend/test/global_ecosystem/global_test_ecosystem/test_backend_identity_ecosystem/py/test_backend_identity_ecosystem.py"]
    tests = [path for path in tests if path.is_file()]
    if not tests:
        print("No focused identity pytest files were found.", file=sys.stderr)
        return 2
    result = subprocess.run([sys.executable, "-m", "pytest", "-q", *map(str, tests)], cwd=root)
    print("IDENTITY CI: " + ("PASS" if result.returncode == 0 else "FAIL"))
    return result.returncode

if __name__ == "__main__":
    raise SystemExit(main())
