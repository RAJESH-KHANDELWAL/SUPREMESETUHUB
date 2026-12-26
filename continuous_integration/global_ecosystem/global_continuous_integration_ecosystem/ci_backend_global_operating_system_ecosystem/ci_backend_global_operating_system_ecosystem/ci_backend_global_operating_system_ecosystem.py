#!/usr/bin/env python3
"""Repository Global OS CI runner."""
from pathlib import Path
import subprocess,sys
root=Path.cwd(); suite=root/"test/global_ecosystem/global_test_ecosystem/test_backend_global_os_ecosystem/py"
if not suite.is_dir(): raise SystemExit(f"Missing Global OS tests: {suite}")
raise SystemExit(subprocess.call([sys.executable,"-m","pytest","-q",str(suite)],cwd=root))
