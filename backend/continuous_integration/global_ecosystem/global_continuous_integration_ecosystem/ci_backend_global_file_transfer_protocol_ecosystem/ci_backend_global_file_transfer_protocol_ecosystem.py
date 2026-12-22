#!/usr/bin/env python3
"""Python CI entry point for a backend global infrastructure component."""
from pathlib import Path
import subprocess, sys
slug = Path(__file__).parent.name
component = slug.removeprefix("ci_backend_global_").removesuffix("_ecosystem")
root = next((p for p in Path(__file__).resolve().parents if (p / "backend/infrastructure/manager.py").is_file()), None)
if root is None: raise SystemExit("Repository root not found.")
test = root / "backend/test/global_ecosystem/global_test_ecosystem/py/global_ecosystem/global_py_ecosystem" / f"py_backend_global_{component}_ecosystem" / f"test_backend_global_{component}_ecosystem.py"
if not test.is_file(): raise SystemExit(f"Python test missing: {test}")
raise SystemExit(subprocess.call([sys.executable, "-m", "pytest", "-q", str(test)], cwd=root))
