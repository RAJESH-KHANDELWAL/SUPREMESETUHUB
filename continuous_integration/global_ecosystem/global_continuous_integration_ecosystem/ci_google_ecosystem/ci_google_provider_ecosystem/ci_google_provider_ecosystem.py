#!/usr/bin/env python3
"""Repository-root entry point for Google Provider Ecosystem CI."""
from pathlib import Path
import runpy
import sys

runner = (
    Path(__file__).resolve().parents[5]
    / "backend"
    / "continuous_integration" / "global_ecosystem" / "global_continuous_integration_ecosystem" / "ci_google_ecosystem"
    / "ci_google_provider_ecosystem"
    / "ci_google_provider_ecosystem.py"
)
if not runner.is_file():
    raise SystemExit(f"Backend Google Provider Ecosystem CI runner is missing: {runner}")
sys.argv[0] = str(runner)
runpy.run_path(str(runner), run_name="__main__")
