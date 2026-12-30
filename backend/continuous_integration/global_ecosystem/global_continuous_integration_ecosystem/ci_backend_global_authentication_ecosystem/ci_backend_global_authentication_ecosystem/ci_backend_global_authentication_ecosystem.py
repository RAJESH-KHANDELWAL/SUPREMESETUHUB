"""Nested CI entrypoint for ci_backend_global_authentication_ecosystem."""
from pathlib import Path
import subprocess
import sys

if __name__ == "__main__":
    raise SystemExit(subprocess.run([sys.executable, str(Path(__file__).resolve().parent.parent / "ci_backend_global_authentication_ecosystem.py")]).returncode)
