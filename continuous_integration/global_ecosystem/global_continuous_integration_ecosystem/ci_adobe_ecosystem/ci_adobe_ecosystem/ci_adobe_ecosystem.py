#!/usr/bin/env python3
"""Root Adobe CI entry point; delegates to the canonical backend runner."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[5]
RUNNER = ROOT / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem.py"
if not RUNNER.is_file():
    print(f"Adobe backend CI runner missing: {RUNNER}", file=sys.stderr)
    raise SystemExit(2)
raise SystemExit(subprocess.run([sys.executable, str(RUNNER), *(sys.argv[1:])], cwd=ROOT, check=False).returncode)
