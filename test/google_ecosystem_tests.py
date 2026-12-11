#!/usr/bin/env python3
"""Unified test entry point for Google CORE/API/ENGINE/STORAGE/SERVER/CLOUD/DATABASE."""
from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ecosystem", choices=["core","api","engine","storage","server","cloud","database","all"], nargs="?", default="all")
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    for root in (here, *here.parents):
        runner = root / "backend" / "ci" / "google_ecosystem_ci.py"
        if runner.is_file():
            return subprocess.run([sys.executable, str(runner), args.ecosystem], cwd=root, check=False).returncode
    print("Google ecosystem tests: shared backend runner not found", file=sys.stderr)
    return 2

if __name__ == "__main__":
    raise SystemExit(main())
