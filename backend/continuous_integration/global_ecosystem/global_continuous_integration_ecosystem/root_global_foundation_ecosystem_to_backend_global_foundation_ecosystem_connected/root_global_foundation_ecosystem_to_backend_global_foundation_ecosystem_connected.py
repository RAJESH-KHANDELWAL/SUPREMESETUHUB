#!/usr/bin/env python3
"""Structural connection check: root_to_backend."""
from pathlib import Path
import json, sys
AREA = "continuous_integration/global_ecosystem/global_continuous_integration_ecosystem"
DIRECTION = "root_to_backend"
here = Path(__file__).resolve()
root = next((p for p in here.parents if (p/"foundation/global_ecosystem/global_foundation_ecosystem").is_dir() and (p/"backend/foundation/global_ecosystem/global_foundation_ecosystem").is_dir()), None)
if root is None:
 print(json.dumps({"connected":False,"error":"Repository or Global Foundation Ecosystem path not found"},indent=2)); sys.exit(1)
checks = {
 "root_global_foundation_ecosystem": (root/"foundation/global_ecosystem/global_foundation_ecosystem").is_dir(),
 "backend_global_foundation_ecosystem": (root/"backend/foundation/global_ecosystem/global_foundation_ecosystem").is_dir(),
 "backend_manager_py": (root/"backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.py").is_file(),
 "backend_manager_php": (root/"backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php").is_file(),
 "root_area": (root/AREA).is_dir(),
 "backend_area": (root/"backend"/AREA).is_dir(),
}
report={"direction":DIRECTION,"area":AREA,"checks":checks,"connected":all(checks.values())}
print(json.dumps(report,indent=2)); sys.exit(0 if report["connected"] else 1)
