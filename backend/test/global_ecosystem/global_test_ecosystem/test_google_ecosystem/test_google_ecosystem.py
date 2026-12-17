"""Run all currently implemented Google ecosystem Python tests."""
from pathlib import Path
import subprocess
import sys

repository_root = Path(__file__).resolve().parents[5]
category_root = Path(__file__).resolve().parent
command = [sys.executable, "-m", "pytest", "-q", str(category_root)]
raise SystemExit(subprocess.call(command, cwd=repository_root))
