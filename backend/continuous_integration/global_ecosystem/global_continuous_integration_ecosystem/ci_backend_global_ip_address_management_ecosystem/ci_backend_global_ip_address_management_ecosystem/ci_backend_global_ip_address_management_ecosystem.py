#!/usr/bin/env python3
"""Python CI entry point for a backend global infrastructure component."""
from pathlib import Path
import subprocess, sys
root = next((p for p in Path(__file__).resolve().parents if (p / "backend/infrastructure/manager.py").is_file()), None)
if root is None: raise SystemExit("Repository root not found.")
test = root / "backend/test/global_ecosystem/global_test_ecosystem/test_backend_infrastructure_global_internet_protocol_address_management_ecosystem/test_backend_infrastructure_global_internet_protocol_address_management_ecosystem.py"
if not test.is_file(): raise SystemExit(f"Python test missing: {test}")
raise SystemExit(subprocess.call([sys.executable, "-m", "pytest", "-q", str(test)], cwd=root))
