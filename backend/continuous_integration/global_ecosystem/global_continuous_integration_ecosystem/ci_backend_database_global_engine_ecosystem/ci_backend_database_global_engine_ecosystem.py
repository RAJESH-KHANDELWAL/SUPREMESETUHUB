#!/usr/bin/env python3
"""BACKEND DATABASE GLOBAL ENGINE ECOSYSTEM CI entry point."""
from pathlib import Path
import subprocess
import sys

RUNNER = Path(__file__).resolve().parent / "ci_backend_database_global_engine_ecosystem" / "ci_backend_database_global_engine_ecosystem.py"
if not RUNNER.is_file():
    raise SystemExit(f"Nested CI runner missing: {RUNNER}")
raise SystemExit(subprocess.call([sys.executable, str(RUNNER)]))
