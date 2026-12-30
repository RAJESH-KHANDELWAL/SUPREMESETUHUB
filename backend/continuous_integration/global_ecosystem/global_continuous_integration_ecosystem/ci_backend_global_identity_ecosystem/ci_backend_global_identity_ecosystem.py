#!/usr/bin/env python3
"""Backend Global Identity CI: validate the global user-identity facade and regressions."""
from pathlib import Path
import subprocess
import sys


def find_repository_root() -> Path | None:
    return next(
        (parent for parent in Path(__file__).resolve().parents
         if (parent / "backend/identity/manager.py").is_file()),
        None,
    )


def main() -> int:
    root = find_repository_root()
    if root is None:
        print("Repository root not found (backend/identity/manager.py).", file=sys.stderr)
        return 2

    required = [
        root / "backend/identity/generator.py",
        root / "backend/authentication/global_ecosystem/global_authentication_ecosystem/user_management/global_ecosystem/global_user_management_ecosystem/service.py",
        root / "backend/identity/global_ecosystem/global_identity_ecosystem/service.py",
        root / "backend/identity/global_ecosystem/global_user_identity_ecosystem/service.py",
    ]
    missing = [str(path.relative_to(root)) for path in required if not path.is_file()]
    if missing:
        print("Missing Global Identity source files: " + ", ".join(missing), file=sys.stderr)
        return 2

    compile_result = subprocess.run(
        [sys.executable, "-m", "compileall", "-q", *map(str, required)],
        cwd=root,
        check=False,
    )
    if compile_result.returncode:
        return compile_result.returncode

    tests = [
        root / "backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_identity_ecosystem/py/test_backend_global_identity_ecosystem.py",
        root / "backend/test/global_ecosystem/global_test_ecosystem/test_backend_identity_ecosystem/py/test_backend_identity_ecosystem.py",
        root / "backend/test/test_identity_gate.py",
    ]
    missing_tests = [str(path.relative_to(root)) for path in tests if not path.is_file()]
    if missing_tests:
        print("Missing Global Identity test files: " + ", ".join(missing_tests), file=sys.stderr)
        return 2

    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", *map(str, tests)],
        cwd=root,
        check=False,
    )
    print("BACKEND GLOBAL IDENTITY CI: " + ("PASS" if result.returncode == 0 else "FAIL"))
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
