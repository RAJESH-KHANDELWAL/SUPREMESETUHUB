#!/usr/bin/env python3
"""Repository-root compatibility entry point for the canonical backend Google DATABASE CI runner."""
from pathlib import Path
import runpy
import sys

repo_root = Path(__file__).resolve().parents[5]
runner = repo_root / "backend" / "continuous_integration" / "global_ecosystem" / "global_continuous_integration_ecosystem" / "ci_google_ecosystem" / "ci_google_database_ecosystem" / "ci_google_database_ecosystem.py"
if not runner.is_file():
    raise SystemExit(f"Backend Google DATABASE CI runner is missing: {runner}")
sys.argv[0] = str(runner)
runpy.run_path(str(runner), run_name="__main__")
