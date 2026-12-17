#!/usr/bin/env python3
"""Run offline regression tests for the audited Adobe ecosystem suites."""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SUITES = {
    "core": ROOT / "backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem",
    "api": ROOT / "backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem",
    "storage": ROOT / "backend/storage/global_ecosystem/global_storage_ecosystem/adobe_storage_ecosystem",
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("suite", choices=(*SUITES, "all"), nargs="?", default="all")
    args = parser.parse_args()
    selected = list(SUITES) if args.suite == "all" else [args.suite]
    tests: list[Path] = []
    missing = [str(SUITES[name].relative_to(ROOT)) for name in selected if not SUITES[name].is_dir()]
    if missing:
        print("ADOBE ECOSYSTEM CI: required suite directories missing:", file=sys.stderr)
        print("\n".join(f" - {item}" for item in missing), file=sys.stderr)
        return 2

    for name in selected:
        found = sorted(SUITES[name].rglob("test_*.py"))
        if not found:
            print(f"ADOBE ECOSYSTEM CI: no Python tests discovered for {name}", file=sys.stderr)
            return 2
        tests.extend(found)

    command = [
        sys.executable, "-m", "pytest", "-q", "--import-mode=importlib",
        *(str(path) for path in tests),
    ]
    print("Adobe suites selected: " + ", ".join(selected), flush=True)
    result = subprocess.run(command, cwd=ROOT, check=False)
    if result.returncode:
        print(f"ADOBE ECOSYSTEM CI: FAIL ({result.returncode})", file=sys.stderr)
        return result.returncode
    print("ADOBE ECOSYSTEM CI: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
