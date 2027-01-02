"""Run Adobe provider_governance_core checks from any working directory."""

from pathlib import Path
import subprocess
import sys


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[6]
    runner = (
        root
        / "backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/test_adobe_ecosystem.py"
    )
    raise SystemExit(subprocess.call([sys.executable, str(runner), "provider_governance_core", *sys.argv[1:]], cwd=root))
