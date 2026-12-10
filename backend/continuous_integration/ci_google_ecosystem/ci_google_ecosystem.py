#!/usr/bin/env python3
"""Central offline CI runner for the provider-level Google ecosystem."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

TEST_PATHS = (
    "backend/test/test_google_ecosystem/test_manager.py",
    "backend/test/test_google_ecosystem/test_official_inventory.py",
    "backend/test/test_google_ecosystem/test_official_source_sync.py",
    "backend/test/test_google_ecosystem/test_google_ecosystem.py",
    "backend/test/test_google_ecosystem/test_google_ecosystem_subsystems.py",
)


def find_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / "backend/global_ecosystem/google_ecosystem/manager.py").is_file():
            return candidate
    raise FileNotFoundError("Repository root not found: Google provider manager is missing.")


def main() -> int:
    try:
        root = find_root(Path(__file__).resolve().parent)
    except FileNotFoundError as exc:
        print(f"GOOGLE ECOSYSTEM CI ERROR: {exc}", file=sys.stderr)
        return 2
    missing = [item for item in TEST_PATHS if not (root / item).is_file()]
    if missing:
        print("GOOGLE ECOSYSTEM CI ERROR: Missing required tests:", file=sys.stderr)
        print("\n".join(f"  - {item}" for item in missing), file=sys.stderr)
        return 2
    command = [sys.executable, "-m", "pytest", "-q", *TEST_PATHS]
    print("GOOGLE ECOSYSTEM CI: provider registry, inventory, source sync, service and subsystem tests")
    result = subprocess.run(command, cwd=root, check=False)
    print("GOOGLE ECOSYSTEM PYTHON TESTS: " + ("PASS" if result.returncode == 0 else "FAIL"))
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
