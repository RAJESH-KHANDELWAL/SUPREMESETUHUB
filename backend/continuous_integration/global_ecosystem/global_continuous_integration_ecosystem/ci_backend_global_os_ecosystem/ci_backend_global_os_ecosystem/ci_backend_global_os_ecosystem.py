#!/usr/bin/env python3
"""Backend Global OS Ecosystem CI runner."""
from pathlib import Path
import subprocess,sys
root=Path(__file__).resolve()
while root!=root.parent and not (root/"backend").is_dir(): root=root.parent
if not (root/"backend").is_dir(): raise SystemExit("Repository root not found")
test=root/"backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_os_ecosystem/py/test_backend_global_os_ecosystem.py"
if not test.is_file(): raise SystemExit(f"Missing OS test: {test}")
raise SystemExit(subprocess.call([sys.executable,"-m","pytest","-q",str(test)],cwd=root))
