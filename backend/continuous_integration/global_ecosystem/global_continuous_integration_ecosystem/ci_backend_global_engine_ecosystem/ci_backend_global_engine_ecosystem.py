#!/usr/bin/env python3
"""BACKEND GLOBAL ENGINE ECOSYSTEM CI entry point."""
from pathlib import Path
import subprocess, sys
runner = Path(__file__).resolve().parent / "ci_backend_global_engine_ecosystem" / "ci_backend_global_engine_ecosystem.py"
if not runner.is_file(): raise SystemExit(f"Nested CI runner missing: {runner}")
raise SystemExit(subprocess.call([sys.executable, str(runner)]))
