#!/usr/bin/env python3
"""Validate canonical backend authentication source and security regressions."""
from pathlib import Path
import os
import subprocess
import sys
from tempfile import TemporaryDirectory


def main() -> int:
    root = next((p for p in Path(__file__).resolve().parents
                 if (p / "backend/authentication/__init__.py").is_file()), None)
    if root is None:
        print("Repository root not found", file=sys.stderr)
        return 2
    source = root / "backend/authentication/global_ecosystem/global_authentication_ecosystem"
    tests = root / "backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_authentication_ecosystem"
    required = [source / name for name in (
        "authentication_connection.py", "authentication_controller.py", "authentication_manager.py",
        "authentication_model.py", "authentication_service.py", "manager.py", "model.py")]
    required.append(tests / "test_backend_global_authentication_ecosystem.py")
    api_test = root / "backend/test/test_authentication_security.py"
    required.append(api_test)
    missing = [str(p.relative_to(root)) for p in required if not p.is_file()]
    if missing:
        print("Missing files: " + ", ".join(missing), file=sys.stderr)
        return 2
    result = subprocess.run([sys.executable, "-m", "compileall", "-q", str(source), str(tests)], cwd=root)
    if result.returncode:
        return result.returncode
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", str(tests), "-p", "test_*.py", "-v"],
        cwd=root, env={**os.environ, "PYTHONPATH": str(root)})
    if result.returncode == 0:
        # Importing the API initializes storage. Keep it off the application database.
        with TemporaryDirectory() as directory:
            result = subprocess.run(
                [sys.executable, "-m", "unittest", "discover", "-s", str(api_test.parent),
                 "-p", api_test.name, "-v"], cwd=root,
                env={**os.environ, "PYTHONPATH": str(root),
                     "SUPREME_DB_PATH": str(Path(directory) / "authentication.db")})
    print("BACKEND GLOBAL AUTHENTICATION CI: " + ("PASS" if result.returncode == 0 else "FAIL"))
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
