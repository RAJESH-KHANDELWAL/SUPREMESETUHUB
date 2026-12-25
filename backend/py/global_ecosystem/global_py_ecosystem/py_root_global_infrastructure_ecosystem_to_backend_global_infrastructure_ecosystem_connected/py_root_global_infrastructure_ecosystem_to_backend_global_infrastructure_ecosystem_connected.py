#!/usr/bin/env python3
from pathlib import Path
import json,sys
AREA="php/global_ecosystem/global_php_ecosystem";DIRECTION="root_to_backend"
h=Path(__file__).resolve();r=next((p for p in h.parents if (p/"infrastructure/global_ecosystem/global_infrastructure_ecosystem").is_dir() and (p/"backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem").is_dir()),None)
if r is None: print(json.dumps({"connected":False,"error":"Repository or Global Infrastructure Ecosystem path not found"},indent=2));sys.exit(1)
c={"root_global_infrastructure_ecosystem":(r/"infrastructure/global_ecosystem/global_infrastructure_ecosystem").is_dir(),"backend_global_infrastructure_ecosystem":(r/"backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem").is_dir(),"backend_manager_py":(r/"backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py").is_file(),"backend_manager_php":(r/"backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php").is_file(),"root_area":(r/AREA).is_dir(),"backend_area":(r/"backend"/AREA).is_dir()}
x={"direction":DIRECTION,"area":AREA,"checks":c,"connected":all(c.values())};print(json.dumps(x,indent=2));sys.exit(0 if x["connected"] else 1)
