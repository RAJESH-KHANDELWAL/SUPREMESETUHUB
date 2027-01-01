"""Validate the Google provider governance references offline."""
from pathlib import Path
import subprocess
import sys

if __name__ == "__main__":
    root = Path(__file__).resolve().parents[6]
    validator = root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_core_ecosystem/validate_governance.py"
    raise SystemExit(subprocess.call([sys.executable, str(validator), "provider"], cwd=root))
