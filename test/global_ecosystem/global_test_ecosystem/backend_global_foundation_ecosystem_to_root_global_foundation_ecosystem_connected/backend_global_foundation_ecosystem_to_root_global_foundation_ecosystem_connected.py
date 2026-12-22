#!/usr/bin/env python3
from pathlib import Path
import json,sys
AREA="test/global_ecosystem/global_test_ecosystem";DIRECTION="backend_to_root"
h=Path(__file__).resolve();r=next((p for p in h.parents if (p/"foundation/global_ecosystem/global_foundation_ecosystem").is_dir() and (p/"backend/foundation/global_ecosystem/global_foundation_ecosystem").is_dir()),None)
if r is None: print(json.dumps({"connected":False,"error":"Repository or Global Foundation Ecosystem path not found"},indent=2));sys.exit(1)
c={"root_global_foundation_ecosystem":(r/"foundation/global_ecosystem/global_foundation_ecosystem").is_dir(),"backend_global_foundation_ecosystem":(r/"backend/foundation/global_ecosystem/global_foundation_ecosystem").is_dir(),"backend_manager_py":(r/"backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.py").is_file(),"backend_manager_php":(r/"backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php").is_file(),"root_area":(r/AREA).is_dir(),"backend_area":(r/"backend"/AREA).is_dir()}
x={"direction":DIRECTION,"area":AREA,"checks":c,"connected":all(c.values())};print(json.dumps(x,indent=2));sys.exit(0 if x["connected"] else 1)
