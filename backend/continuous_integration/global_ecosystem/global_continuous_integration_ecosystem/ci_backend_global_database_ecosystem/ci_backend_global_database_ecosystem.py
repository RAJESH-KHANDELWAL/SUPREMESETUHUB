#!/usr/bin/env python3
"""BACKEND GLOBAL DATABASE ECOSYSTEM CI entry point."""
from pathlib import Path
import subprocess
import sys

RUNNER = Path(__file__).resolve().parent / "ci_backend_global_database_ecosystem" / "ci_backend_global_database_ecosystem.py"
if not RUNNER.is_file():
    raise SystemExit(f"Nested CI runner missing: {RUNNER}")
raise SystemExit(subprocess.call([sys.executable, str(RUNNER)]))
