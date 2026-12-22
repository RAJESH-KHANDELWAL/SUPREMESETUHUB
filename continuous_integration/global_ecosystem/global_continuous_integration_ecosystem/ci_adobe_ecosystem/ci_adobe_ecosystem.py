#!/usr/bin/env python3
"""Global Adobe CI entry point delegating to the canonical backend runner."""
from pathlib import Path
import os
import runpy
import sys

if os.environ.get("GITHUB_ACTIONS", "").lower() == "true":
    print("ADOBE ECOSYSTEM CI: root compatibility entry point skipped; workflow runs the backend canonical runner once.")
    raise SystemExit(0)

repository_root = Path(__file__).resolve().parents[4]
runner = (
    repository_root
    / "backend"
    / "continuous_integration"
    / "global_ecosystem"
    / "global_continuous_integration_ecosystem"
    / "ci_adobe_ecosystem"
    / "ci_adobe_ecosystem"
    / "ci_adobe_ecosystem.py"
)
if not runner.is_file():
    raise SystemExit(f"Canonical backend Adobe ecosystem CI runner is missing: {runner}")
sys.argv[0] = str(runner)
runpy.run_path(str(runner), run_name="__main__")
