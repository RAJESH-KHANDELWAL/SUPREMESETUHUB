"""Run the provider configuration and first-party API source contracts."""

from pathlib import Path
import subprocess
import sys

if __name__ == "__main__":
    runner = Path(__file__).resolve().parents[2] / "ci_adobe_ecosystem.py"
    for suite in ("provider", "provider_api"):
        subprocess.run([sys.executable, str(runner), suite], check=True)
