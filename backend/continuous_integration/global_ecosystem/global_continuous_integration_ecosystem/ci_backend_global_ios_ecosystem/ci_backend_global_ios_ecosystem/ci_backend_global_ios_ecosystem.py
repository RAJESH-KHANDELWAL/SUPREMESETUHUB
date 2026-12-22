#!/usr/bin/env python3
"""Python CI entry point for the Backend Global iOS Infrastructure Ecosystem."""
from pathlib import Path
import subprocess
import sys

TEST = "backend/test/test_backend_global_ios_ecosystem.py"
root = next(
    (p for p in Path(__file__).resolve().parents
     if (p / "backend/infrastructure/manager.py").is_file()),
    None,
)
if root is None or not (root / TEST).is_file():
    raise SystemExit(f"Repository root or iOS test missing: {TEST}")
raise SystemExit(subprocess.call(
    [sys.executable, "-m", "pytest", "-q", str(root / TEST)], cwd=root
))
