#!/usr/bin/env python3
"""integration category entry point; executes the shared User Identification CI suite."""
from pathlib import Path
import runpy
import sys

root = next((p for p in Path(__file__).resolve().parents if (p / "backend/authentication/__init__.py").is_file()), None)
if root is None:
    raise SystemExit("Repository root not found (backend/authentication/__init__.py).")
runner = root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_user_identification_ecosystem/ci_backend_user_identification_ecosystem.py"
if not runner.is_file():
    raise SystemExit(f"Shared User Identification CI runner is missing: {runner}")
sys.argv[0] = str(runner)
runpy.run_path(str(runner), run_name="__main__")
