#!/usr/bin/env python3
"""Run the focused Google SERVER ecosystem suite through the shared CI runner."""
from __future__ import annotations
import subprocess
import sys
from pathlib import Path

def main() -> int:
    for root in (Path(__file__).resolve().parent, *Path(__file__).resolve().parents):
        runner = root / "backend" / "ci_google_ecosystem" / "ci_google_ecosystem.py"
        if runner.is_file():
            return subprocess.run(
                [sys.executable, str(runner), "server"],
                cwd=root,
                check=False,
            ).returncode
    print("Google SERVER CI: shared backend runner not found", file=sys.stderr)
    return 2

if __name__ == "__main__":
    raise SystemExit(main())
