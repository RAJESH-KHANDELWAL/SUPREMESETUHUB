#!/usr/bin/env python3
"""Backend-scoped structural CI for Hotspot."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[4]
REQUIRED = (
 "hotspot/global_ecosystem/global_hotspot_ecosystem/backend_global_hotspot_ecosystem/README.md",
 "hotspot/global_ecosystem/global_hotspot_ecosystem/backend_global_hotspot_ecosystem/manager.py",
 "hotspot/global_ecosystem/global_hotspot_ecosystem/backend_global_hotspot_ecosystem/config.py",
 "hotspot/global_ecosystem/global_hotspot_ecosystem/backend_global_hotspot_ecosystem/api.py",
 "hotspot/global_ecosystem/global_hotspot_ecosystem/backend_global_hotspot_ecosystem/service.py",
 "hotspot/global_ecosystem/global_hotspot_ecosystem/backend_global_hotspot_ecosystem/config.example.json",
 "test/global_test_ecosystem/global_py_ecosystem/test_backend_global_hotspot_ecosystem.py",
 "test/global_test_ecosystem/global_php_ecosystem/test_backend_global_hotspot_ecosystem.php")
missing = [p for p in REQUIRED if not (ROOT / p).is_file()]
if missing:
 print("Missing backend Hotspot files:", *missing, sep="\n- ", file=sys.stderr)
 raise SystemExit(1)
print("Backend Global Hotspot CI: PASS")
