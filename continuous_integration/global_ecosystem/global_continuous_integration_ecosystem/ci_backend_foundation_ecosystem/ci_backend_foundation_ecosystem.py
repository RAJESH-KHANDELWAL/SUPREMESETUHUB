#!/usr/bin/env python3
"""Backend Foundation Ecosystem CI entry point delegating to the canonical backend runner."""
from pathlib import Path
import runpy
import sys

root = next((p for p in (Path(__file__).resolve().parent, *Path(__file__).resolve().parents) if (p / "backend/foundation/manager.py").is_file()), None)
if root is None:
    raise SystemExit("Backend Foundation repository root is missing.")
runner = root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_foundation_ecosystem/ci_backend_foundation_ecosystem/ci_backend_foundation_ecosystem.py"
if not runner.is_file():
    raise SystemExit(f"Canonical Backend Foundation Ecosystem CI runner is missing: {runner}")
sys.argv[0] = str(runner)
runpy.run_path(str(runner), run_name="__main__")
