#!/usr/bin/env python3
"""Backend WiFi CI entry point; delegates to the canonical backend WiFi CI runner."""
from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CANONICAL_RUNNER = (
    ROOT / "backend" / "continuous_integration" / "global_ecosystem"
    / "global_continuous_integration_ecosystem" / "ci_wifi_ecosystem"
    / "ci_wifi_ecosystem.py"
)

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ecosystem", choices=("all", "wifi", "core", "engine", "config", "provider"), nargs="?", default="all")
    args = parser.parse_args()
    if not CANONICAL_RUNNER.is_file():
        print(f"Canonical backend WiFi CI runner missing: {CANONICAL_RUNNER}", file=sys.stderr)
        return 2
    return subprocess.run([sys.executable, str(CANONICAL_RUNNER), args.ecosystem], cwd=ROOT, check=False).returncode

if __name__ == "__main__":
    raise SystemExit(main())
