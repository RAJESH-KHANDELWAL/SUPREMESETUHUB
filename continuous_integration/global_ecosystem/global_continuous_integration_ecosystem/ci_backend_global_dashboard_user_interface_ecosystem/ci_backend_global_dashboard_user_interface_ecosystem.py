#!/usr/bin/env python3
from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parents[5]
TEST=ROOT/"backend/test/global_ecosystem/global_test_ecosystem/test_global_dashboard_user_interface_ecosystem/py/test_global_dashboard_user_interface_ecosystem.py"
if __name__=="__main__":
    if not TEST.is_file(): print(f"Required UI test is missing: {TEST}",file=sys.stderr); raise SystemExit(2)
    raise SystemExit(subprocess.run([sys.executable,"-m","pytest","-q","--import-mode=importlib",str(TEST)],cwd=ROOT,check=False).returncode)
