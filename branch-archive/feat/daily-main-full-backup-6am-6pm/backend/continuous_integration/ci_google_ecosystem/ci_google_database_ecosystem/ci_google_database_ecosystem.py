#!/usr/bin/env python3
"""Canonical nested Google DATABASE CI entry point."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[4]
runner = (
    root
    / "backend"
    / "continuous_integration"
    / "ci_google_ecosystem"
    / "ci_google_ecosystem"
    / "ci_google_ecosystem.py"
)
if not runner.is_file():
    raise SystemExit(f"Shared Google ecosystem CI runner missing: {runner}")

raise SystemExit(
    subprocess.run([sys.executable, str(runner), "database"], cwd=root, check=False).returncode
)
