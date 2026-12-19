#!/usr/bin/env python3
"""Repository-root entry point for WiFi ecosystem CI."""
from pathlib import Path
import runpy
import sys

runner = Path(__file__).resolve().parents[4] / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_wifi_ecosystem/ci_wifi_ecosystem.py"
if not runner.is_file():
    raise SystemExit(f"Backend WiFi CI runner is missing: {runner}")
sys.argv[0] = str(runner)
runpy.run_path(str(runner), run_name="__main__")
