#!/usr/bin/env python3
"""Repository entry point for the mirrored Google ecosystem CI runner."""
from pathlib import Path
import os
import runpy
import sys

repo_root = Path(__file__).resolve().parents[5]
runner = (
    repo_root
    / "backend"
    / "continuous_integration"
    / "global_ecosystem"
    / "global_continuous_integration_ecosystem"
    / "ci_google_ecosystem"
    / "ci_google_ecosystem"
    / "ci_google_ecosystem.py"
)
if not runner.is_file():
    raise SystemExit(f"Backend Google ecosystem CI runner is missing: {runner}")

os.chdir(repo_root)
sys.argv[0] = str(runner)
runpy.run_path(str(runner), run_name="__main__")
