#!/usr/bin/env python3
"""Run the focused Google CLOUD ecosystem regression suite."""
from __future__ import annotations
import subprocess
import sys
from pathlib import Path

def main() -> int:
    here = Path(__file__).resolve().parent
    for root in (here, *here.parents):
        runner = root / "backend" / "ci" / "google_ecosystem_ci.py"
        if runner.is_file():
            return subprocess.run(
                [sys.executable, str(runner), "cloud"],
                cwd=root,
                check=False,
            ).returncode
    print("Google CLOUD CI: shared backend runner not found", file=sys.stderr)
    return 2

if __name__ == "__main__":
    raise SystemExit(main())
