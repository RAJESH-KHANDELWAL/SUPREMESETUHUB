#!/usr/bin/env python3
"""Canonical WiFi ecosystem Python contract-test runner."""
from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
PACKAGES = {
    "wifi": "backend/test/global_ecosystem/global_test_ecosystem/test_wifi_ecosystem/py/py_wifi_wifi_ecosystem/test_wifi_wifi_ecosystem.py",
    "core": "backend/test/global_ecosystem/global_test_ecosystem/test_wifi_ecosystem/py/py_wifi_core_ecosystem/test_wifi_core_ecosystem.py",
    "engine": "backend/test/global_ecosystem/global_test_ecosystem/test_wifi_ecosystem/py/py_wifi_engine_ecosystem/test_wifi_engine_ecosystem.py",
    "config": "backend/test/global_ecosystem/global_test_ecosystem/test_wifi_ecosystem/py/py_wifi_config_ecosystem/test_wifi_config_ecosystem.py",
    "provider": "backend/test/global_ecosystem/global_test_ecosystem/test_wifi_ecosystem/py/py_wifi_provider_ecosystem/test_wifi_provider_ecosystem.py",
}

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ecosystem", choices=(*PACKAGES, "all"), nargs="?", default="all")
    selected = list(PACKAGES) if parser.parse_args().ecosystem == "all" else [parser.parse_args().ecosystem]
    files = [ROOT / PACKAGES[name] for name in selected]
    missing = [str(path.relative_to(ROOT)) for path in files if not path.is_file()]
    if missing:
        print("WIFI ECOSYSTEM CI: required Python tests missing:\n" + "\n".join(missing), file=sys.stderr)
        return 2
    print("WiFi Python suites: " + ", ".join(selected), flush=True)
    result = subprocess.run([sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *(str(p) for p in files)], cwd=ROOT, check=False)
    if result.returncode:
        print(f"WIFI PYTHON CI: FAIL ({result.returncode})", file=sys.stderr)
        return result.returncode
    print("WIFI PYTHON CI: PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
