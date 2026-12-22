#!/usr/bin/env python3
"""Repository Backend Android Ecosystem CI entry point."""
from pathlib import Path
import subprocess
import sys

root = Path.cwd()
suite = root / "test/global_ecosystem/global_test_ecosystem/test_backend_android_ecosystem/py"
if not suite.is_dir():
    raise SystemExit(f"Missing Backend Android tests: {suite}")
raise SystemExit(subprocess.call([sys.executable, "-m", "pytest", "-q", str(suite)], cwd=root))
