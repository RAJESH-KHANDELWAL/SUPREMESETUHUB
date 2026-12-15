#!/usr/bin/env python3
"""Repository-root entry point for Google CLOUD CI."""
from pathlib import Path
import runpy,sys
runner=Path(__file__).resolve().parents[2]/"backend"/"ci_google_ecosystem"/"ci_google_cloud_ecosystem"/"ci_google_cloud_ecosystem.py"
if not runner.is_file(): raise SystemExit(f"Backend Google CLOUD runner missing: {runner}")
sys.argv[0]=str(runner)
runpy.run_path(str(runner),run_name="__main__")
