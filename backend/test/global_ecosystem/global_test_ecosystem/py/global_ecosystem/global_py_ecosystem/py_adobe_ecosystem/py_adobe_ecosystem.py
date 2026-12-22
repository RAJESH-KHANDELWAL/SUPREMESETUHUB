"""Canonical Adobe ecosystem Python test suite.

Provider-specific tests live under py_adobe_provider_ecosystem. The wider
Adobe ecosystem runner discovers and executes every category suite here.
"""
from pathlib import Path
import subprocess
import sys

REPOSITORY_ROOT = Path(__file__).resolve().parents[8]
ECOSYSTEM_TEST_ROOT = Path(__file__).resolve().parent
command = [sys.executable, "-m", "pytest", "-q", str(ECOSYSTEM_TEST_ROOT)]
raise SystemExit(subprocess.call(command, cwd=REPOSITORY_ROOT))
