#!/usr/bin/env python3
"""Repository-scoped structural CI for Backend Global Hotspot."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[4]
REQUIRED = (
 "backend/hotspot/global_ecosystem/global_hotspot_ecosystem/backend_global_hotspot_ecosystem/README.md",
 "backend/hotspot/global_ecosystem/global_hotspot_ecosystem/backend_global_hotspot_ecosystem/manager.py",
 "workflow/global_ecosystem/global_workflow_ecosystem/workflow_backend_global_hotspot_ecosystem/workflow_backend_global_hotspot_ecosystem.yml",
 "backend/workflow/global_ecosystem/global_workflow_ecosystem/workflow_backend_global_hotspot_ecosystem/workflow_backend_global_hotspot_ecosystem.yml",
 "test/global_test_ecosystem/global_py_ecosystem/test_backend_global_hotspot_ecosystem.py",
 "test/global_test_ecosystem/global_php_ecosystem/test_backend_global_hotspot_ecosystem.php",
 "backend/test/global_test_ecosystem/global_py_ecosystem/test_backend_global_hotspot_ecosystem.py",
 "backend/test/global_test_ecosystem/global_php_ecosystem/test_backend_global_hotspot_ecosystem.php")
missing = [p for p in REQUIRED if not (ROOT / p).is_file()]
if missing:
 print("Missing Hotspot files:", *missing, sep="\n- ", file=sys.stderr)
 raise SystemExit(1)
print("Repository Backend Global Hotspot CI: PASS")
