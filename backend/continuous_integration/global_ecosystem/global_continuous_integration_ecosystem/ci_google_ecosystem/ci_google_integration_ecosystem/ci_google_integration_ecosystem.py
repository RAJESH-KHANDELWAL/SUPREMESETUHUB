#!/usr/bin/env python3
"""Backend entry point for Google integration ecosystem CI."""
from pathlib import Path
import subprocess
import sys

backend = Path(__file__).resolve().parents[3]
root = backend.parent
runner = backend / "continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py"
if not runner.is_file():
    raise SystemExit("Canonical backend Google CI runner is missing.")
raise SystemExit(subprocess.run([sys.executable, str(runner), "integration"], cwd=root, check=False).returncode)
