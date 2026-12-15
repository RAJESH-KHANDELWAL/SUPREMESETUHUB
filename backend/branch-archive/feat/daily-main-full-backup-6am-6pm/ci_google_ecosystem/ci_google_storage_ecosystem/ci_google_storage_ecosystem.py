#!/usr/bin/env python3
"""Repository-root entry point for Google STORAGE CI."""
from pathlib import Path
import runpy,sys
runner=Path(__file__).resolve().parents[2]/"backend"/"ci_google_ecosystem"/"ci_google_storage_ecosystem"/"ci_google_storage_ecosystem.py"
if not runner.is_file(): raise SystemExit(f"Backend Google STORAGE runner missing: {runner}")
sys.argv[0]=str(runner)
runpy.run_path(str(runner),run_name="__main__")
