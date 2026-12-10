#!/usr/bin/env python3
"""Run the offline regression and compilation checks for the independent GLOBAL ENGINE layer."""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ENGINE_ROOT = Path("backend/engine/global_ecosystem/global_engine_ecosystem")
TESTS = (
    Path("backend/test/test_global_engine_ecosystem.py"),
    Path("backend/test/test_global_engine_provider_hierarchy.py"),
    Path("backend/test/test_global_supreme_ecosystem_catalog.py"),
)


def find_repository_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / ENGINE_ROOT / "catalog.py").is_file():
            return candidate
    raise FileNotFoundError("Repository root not found: GLOBAL ENGINE catalog.py is missing")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install-deps", action="store_true",
                        help="Install backend/requirements.txt and pytest before testing.")
    args = parser.parse_args()
    try:
        root = find_repository_root(Path(__file__).resolve().parent)
    except FileNotFoundError as exc:
        print(f"GOOGLE ENGINE CI ERROR: {exc}", file=sys.stderr)
        return 2

    mirrors = (
        ("ci_google_engine_ecosystem/ci_google_engine_ecosystem.py",
         "backend/ci_google_engine_ecosystem/ci_google_engine_ecosystem.py"),
        ("ci_google_engine_ecosystem/ci_google_engine_ecosystem.php",
         "backend/ci_google_engine_ecosystem/ci_google_engine_ecosystem.php"),
        ("ci_google_engine_ecosystem/README.md",
         "backend/ci_google_engine_ecosystem/README.md"),
    )
    for first, second in mirrors:
        a, b = root / first, root / second
        if not a.is_file() or not b.is_file():
            print(f"GOOGLE ENGINE CI ERROR: Missing mirrored file: {first} / {second}", file=sys.stderr)
            return 2
        if a.read_bytes() != b.read_bytes():
            print(f"GOOGLE ENGINE CI ERROR: Mirrored files differ: {first} / {second}", file=sys.stderr)
            return 2

    missing = [str(path) for path in TESTS if not (root / path).is_file()]
    if missing:
        print("GOOGLE ENGINE CI ERROR: Required regression tests are missing:", file=sys.stderr)
        print("\n".join(f"  - {path}" for path in missing), file=sys.stderr)
        return 2

    if args.install_deps:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r",
             str(root / "backend/requirements.txt"), "pytest>=8.0,<9.0"],
            cwd=root, check=False,
        )
        if result.returncode:
            print("GOOGLE ENGINE CI ERROR: Dependency installation failed.", file=sys.stderr)
            return result.returncode

    command = [sys.executable, "-m", "pytest", "-q", *[str(path) for path in TESTS]]
    print("GOOGLE ENGINE ECOSYSTEM CI")
    print(f"Repository: {root}")
    print("Coverage: ENGINE catalog, provider hierarchy, package completeness, and layer isolation")
    result = subprocess.run(command, cwd=root, check=False)
    if result.returncode:
        print(f"GOOGLE ENGINE CI RESULT: FAIL (pytest exit code {result.returncode})")
        return result.returncode

    compile_result = subprocess.run(
        [sys.executable, "-m", "compileall", "-q", str(ENGINE_ROOT)],
        cwd=root, check=False,
    )
    if compile_result.returncode:
        print("GOOGLE ENGINE CI RESULT: FAIL (Python compilation)", file=sys.stderr)
        return compile_result.returncode

    print("GOOGLE ENGINE CI RESULT: PASS (pytest + Python compilation)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
