"""Delegate to the backend Adobe governance checks."""

from pathlib import Path
import subprocess
import sys

if __name__ == "__main__":
    root = Path(__file__).resolve().parents[6]
    raise SystemExit(
        subprocess.call(
            [
                sys.executable,
                str(
                    root
                    / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_core_ecosystem/ci_adobe_provider_governance_core_ecosystem/ci_adobe_provider_governance_core_ecosystem.py"
                ),
            ],
            cwd=root,
        )
    )
