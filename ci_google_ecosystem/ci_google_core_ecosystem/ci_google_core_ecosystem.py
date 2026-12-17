#!/usr/bin/env python3
"""Canonical nested entry point for Google CORE Ecosystem CI."""
from pathlib import Path
import subprocess
import sys
root = Path(__file__).resolve().parents[3]
runner = root / "backend" / "ci_google_ecosystem" / "ci_google_ecosystem.py"
if not runner.is_file():
    raise SystemExit(f"Shared Google ecosystem CI runner is missing: {runner}")
result = subprocess.run([sys.executable, str(runner), "core"], cwd=root, check=False)
raise SystemExit(result.returncode)
