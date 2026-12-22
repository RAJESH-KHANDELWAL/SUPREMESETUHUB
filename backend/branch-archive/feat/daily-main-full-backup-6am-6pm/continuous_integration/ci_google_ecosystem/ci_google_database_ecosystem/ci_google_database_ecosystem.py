#!/usr/bin/env python3
"""Repository-root compatibility entry point for the canonical backend Google DATABASE CI runner."""
from pathlib import Path
import os
import runpy
import sys

if os.environ.get("GITHUB_ACTIONS", "").lower() == "true":
    print("GOOGLE DATABASE CI: root compatibility entry point skipped; workflow runs the backend canonical runner once.")
    raise SystemExit(0)

repo_root = Path(__file__).resolve().parents[3] if "database" == "database" else Path(__file__).resolve().parents[2]
runner = repo_root / "backend" / ("continuous_integration" if "database" == "database" else "ci_google_ecosystem") / "ci_google_ecosystem" / "ci_google_database_ecosystem" / "ci_google_database_ecosystem.py" if "database" == "database" else repo_root / "backend" / "ci_google_ecosystem" / "ci_google_database_ecosystem" / "ci_google_database_ecosystem.py"
if not runner.is_file():
    raise SystemExit(f"Backend Google DATABASE CI runner is missing: {runner}")
sys.argv[0] = str(runner)
runpy.run_path(str(runner), run_name="__main__")
