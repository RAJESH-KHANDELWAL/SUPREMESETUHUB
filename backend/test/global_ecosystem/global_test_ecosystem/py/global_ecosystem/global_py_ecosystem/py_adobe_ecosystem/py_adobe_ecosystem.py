"""Run all implemented Adobe Core Python test suites, matching Google layout."""
from pathlib import Path
import subprocess
import sys

repository_root = Path(__file__).resolve().parents[8]
adobe_test_root = Path(__file__).resolve().parent
command = [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", str(adobe_test_root)]
raise SystemExit(subprocess.call(command, cwd=repository_root))
