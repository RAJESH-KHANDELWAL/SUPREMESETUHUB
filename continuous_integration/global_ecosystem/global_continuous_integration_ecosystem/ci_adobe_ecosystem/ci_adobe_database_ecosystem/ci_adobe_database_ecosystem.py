#!/usr/bin/env python3
"""Root Adobe DATABASE CI entry point; delegates to backend."""
from pathlib import Path
import subprocess, sys
ROOT = Path(__file__).resolve().parents[5]
RUNNER = ROOT / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_database_ecosystem/ci_adobe_database_ecosystem.py"
if not RUNNER.is_file():
    print(f"Missing backend Adobe DATABASE CI runner: {RUNNER}", file=sys.stderr); raise SystemExit(2)
raise SystemExit(subprocess.run([sys.executable, str(RUNNER), *sys.argv[1:]], cwd=ROOT, check=False).returncode)
