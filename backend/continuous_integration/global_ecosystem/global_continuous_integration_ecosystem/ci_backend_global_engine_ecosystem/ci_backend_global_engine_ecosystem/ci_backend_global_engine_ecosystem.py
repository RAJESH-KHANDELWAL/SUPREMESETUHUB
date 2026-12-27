#!/usr/bin/env python3
"""Delegate BACKEND GLOBAL ENGINE CI to the canonical backend-owned runner."""
from pathlib import Path
import subprocess
import sys

ROOT = next(
    (parent for parent in Path(__file__).resolve().parents
     if (parent / "backend" / "__init__.py").is_file()),
    None,
)
if ROOT is None:
    raise SystemExit("Repository root not found.")

RUNNER = (
    ROOT / "backend" / "continuous_integration" / "global_ecosystem"
    / "global_continuous_integration_ecosystem" / "ci_global_engine_ecosystem"
    / "ci_global_engine_ecosystem.py"
)
if not RUNNER.is_file():
    raise SystemExit(f"Canonical GLOBAL ENGINE CI runner missing: {RUNNER}")

raise SystemExit(subprocess.call([sys.executable, str(RUNNER)], cwd=ROOT))
