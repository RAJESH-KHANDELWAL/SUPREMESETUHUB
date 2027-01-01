#!/usr/bin/env python3
"""Run the standalone offline Google API Ecosystem regression suite.

Canonical backend API CI runner. The repository-level entry point delegates here. Run from the repository root with either:
    python continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_api_ecosystem/ci_google_api_ecosystem.py
    python backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_api_ecosystem/ci_google_api_ecosystem.py
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

API_ROOT = "backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem"
TEST_PATHS = (
    f"{API_ROOT}/google_calendar_api_ecosystem/test_manager.py",
    f"{API_ROOT}/google_drive_api_ecosystem/test_manager.py",
    f"{API_ROOT}/google_gmail_api_ecosystem/test_manager.py",
    f"{API_ROOT}/google_official_data/test_manager.py",
    f"{API_ROOT}/test.py",
    f"{API_ROOT}/test_google_api_ecosystem.py",
    f"{API_ROOT}/official_catalog/test.py",
    f"{API_ROOT}/google_provider_api_ecosystem/test_provider_api.py",
    "backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py/py_google_api_ecosystem/test_google_api_ecosystem.py",
)


def find_repository_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / API_ROOT / "README.md").is_file():
            return candidate
    raise FileNotFoundError(
        "Repository root not found: expected " + API_ROOT + "/README.md"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--install-deps",
        action="store_true",
        help="Install backend/requirements.txt and pytest before running tests.",
    )
    args = parser.parse_args()

    try:
        repo_root = find_repository_root(Path(__file__).resolve().parent)
    except FileNotFoundError as exc:
        print(f"GOOGLE API CI ERROR: {exc}", file=sys.stderr)
        return 2

    mirror_pairs = (
        (
            repo_root / "continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_api_ecosystem/ci_google_api_ecosystem.py",
            repo_root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_api_ecosystem/ci_google_api_ecosystem.py",
        ),
        (
            repo_root / "continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_api_ecosystem/ci_google_api_ecosystem.php",
            repo_root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_api_ecosystem/ci_google_api_ecosystem.php",
        ),
        (
            repo_root / "continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_api_ecosystem/README.md",
            repo_root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_api_ecosystem/README.md",
        ),
    )
    for primary, mirror in mirror_pairs:
        if not primary.is_file() or not mirror.is_file():
            print(
                f"GOOGLE API CI ERROR: Required repository/backend CI file is missing: {primary} / {mirror}",
                file=sys.stderr,
            )
            return 2
    if mirror_pairs[2][0].read_bytes() != mirror_pairs[2][1].read_bytes():
        print(
            "GOOGLE API CI ERROR: Repository and backend README documentation differs.",
            file=sys.stderr,
        )
        return 2

    api_root = repo_root / API_ROOT
    required = [
        api_root / "README.md",
        *(repo_root / path for path in TEST_PATHS),
        repo_root / "backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/product_ecosystem_index.json",
    ]
    missing = [str(path.relative_to(repo_root)) for path in required if not path.is_file()]
    if missing:
        print("GOOGLE API CI ERROR: Required files are missing:", file=sys.stderr)
        for path in missing:
            print(f"  - {path}", file=sys.stderr)
        return 2

    if args.install_deps:
        requirements = repo_root / "backend" / "requirements.txt"
        install = subprocess.run(
            [
                sys.executable,
                "-m",
                "pip",
                "install",
                "-r",
                str(requirements),
                "pytest>=8.0,<9.0",
            ],
            cwd=repo_root,
            check=False,
        )
        if install.returncode:
            print("GOOGLE API CI ERROR: Dependency installation failed.", file=sys.stderr)
            return install.returncode

    command = [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *TEST_PATHS]
    print("GOOGLE API ECOSYSTEM CI")
    print(f"Repository: {repo_root}")
    print(f"Test files: {len(TEST_PATHS)}")
    print("Coverage: 129-product Core parity, 23 API families, adapter imports, transport safeguards")
    print("Command:", " ".join(command))
    result = subprocess.run(command, cwd=repo_root, check=False)
    if result.returncode == 0:
        print("GOOGLE API ECOSYSTEM CI RESULT: PASS")
    else:
        print(f"GOOGLE API ECOSYSTEM CI RESULT: FAIL (exit code {result.returncode})")
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
