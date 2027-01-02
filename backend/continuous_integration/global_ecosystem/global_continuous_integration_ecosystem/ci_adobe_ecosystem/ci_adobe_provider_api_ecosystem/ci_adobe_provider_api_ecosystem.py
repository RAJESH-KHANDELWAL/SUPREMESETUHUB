"""Run Adobe provider_api checks from any working directory."""

from pathlib import Path
import subprocess
import sys


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[6]
    runner = (
        root
        / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem.py"
    )
    raise SystemExit(
        subprocess.call([sys.executable, str(runner), "provider_api", *sys.argv[1:]], cwd=root)
    )
