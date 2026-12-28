"""Run all implemented Google ecosystem Python test suites."""
from pathlib import Path
import subprocess
import sys

repository_root = Path(__file__).resolve().parents[8]
google_test_root = Path(__file__).resolve().parent
command = [sys.executable, "-m", "pytest", "-q", str(google_test_root)]
raise SystemExit(subprocess.call(command, cwd=repository_root))
