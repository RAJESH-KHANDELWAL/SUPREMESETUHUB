#!/usr/bin/env python3
"""Run the Foundation ecosystem's canonical Python contract test."""
from pathlib import Path
import subprocess, sys
root = next((p for p in Path(__file__).resolve().parents if (p / "backend/foundation/manager.py").is_file()), None)
if root is None: raise SystemExit("Repository root not found: backend/foundation/manager.py")
test = root / "backend/test/global_ecosystem/global_test_ecosystem/py/global_ecosystem/global_py_ecosystem/py_backend_global_operating_system_ecosystem/test_backend_global_operating_system_ecosystem.py"
if not test.is_file(): raise SystemExit(f"Python Foundation test missing: {test}")
raise SystemExit(subprocess.call([sys.executable, "-m", "pytest", "-q", str(test)], cwd=root))
