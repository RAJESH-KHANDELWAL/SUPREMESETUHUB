#!/usr/bin/env python3
"""Global CI entry point delegating to the canonical backend Google CI runner."""
from pathlib import Path
import runpy
import sys

repository_root = Path(__file__).resolve().parents[4]
runner = (
    repository_root
    / "backend"
    / "continuous_integration"
    / "global_ecosystem"
    / "global_continuous_integration_ecosystem"
    / "ci_google_ecosystem"
    / "ci_google_ecosystem"
    / "ci_google_ecosystem.py"
)
if not runner.is_file():
    raise SystemExit(f"Canonical backend Google ecosystem CI runner is missing: {runner}")
sys.argv[0] = str(runner)
runpy.run_path(str(runner), run_name="__main__")
