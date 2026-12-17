#!/usr/bin/env python3
"""Repository-root entry point for Google integration ecosystem CI."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[5]
runner = root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py"
if not runner.is_file():
    raise SystemExit("Canonical backend Google CI runner is missing.")
raise SystemExit(subprocess.run([sys.executable, str(runner), "integration"], cwd=root, check=False).returncode)
