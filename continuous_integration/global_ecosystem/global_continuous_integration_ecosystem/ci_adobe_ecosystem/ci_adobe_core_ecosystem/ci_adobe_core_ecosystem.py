#!/usr/bin/env python3
"""Repository-root compatibility entry point for the canonical Adobe Core CI runner."""
from pathlib import Path
import os
import runpy
import sys

if os.environ.get("GITHUB_ACTIONS", "").lower() == "true":
    print("ADOBE CORE CI: root compatibility entry point skipped; workflow runs backend CI once.")
    raise SystemExit(0)

repo_root = Path(__file__).resolve().parents[5]
runner = repo_root / "backend" / "continuous_integration" / "global_ecosystem" / "global_continuous_integration_ecosystem" / "ci_adobe_ecosystem" / "ci_adobe_core_ecosystem" / "ci_adobe_core_ecosystem.py"
if not runner.is_file():
    raise SystemExit(f"Backend Adobe Core CI runner is missing: {runner}")
sys.argv[0] = str(runner)
runpy.run_path(str(runner), run_name="__main__")
