#!/usr/bin/env python3
"""Repository-level entry point for the backend Global Dashboard Ecosystem CI runner."""
from pathlib import Path
import runpy
import sys

ROOT = Path(__file__).resolve().parents[4]
runner = ROOT / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_dashboard_ecosystem/ci_backend_global_dashboard_ecosystem.py"
if not runner.is_file():
    raise SystemExit(f"Canonical backend Global Dashboard Ecosystem CI runner is missing: {runner}")
sys.argv[0] = str(runner)
runpy.run_path(str(runner), run_name="__main__")
