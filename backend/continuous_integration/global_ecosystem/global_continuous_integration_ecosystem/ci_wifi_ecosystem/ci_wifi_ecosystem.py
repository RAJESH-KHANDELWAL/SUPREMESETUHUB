#!/usr/bin/env python3
"""Canonical WiFi ecosystem Python contract-test runner."""
from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
PACKAGES = {
    "wifi": "backend/wifi/global_ecosystem/global_wifi_ecosystem/test/py/test_catalog.py",
    "core": "backend/core/global_ecosystem/global_core_ecosystem/global_wifi_core_ecosystem/test/py/test_contract.py",
    "engine": "backend/engine/global_ecosystem/global_engine_ecosystem/global_wifi_engine_ecosystem/test/py/test_contract.py",
    "config": "backend/config/global_ecosystem/global_config_ecosystem/global_wifi_config_ecosystem/test/py/test_contract.py",
    "provider": "backend/provider/global_ecosystem/global_provider_ecosystem/global_wifi_provider_ecosystem/test/py/test_contract.py",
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
