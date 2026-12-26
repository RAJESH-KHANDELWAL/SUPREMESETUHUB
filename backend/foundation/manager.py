"""Backend Foundation manager with all six cross-layer directions."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[2]
FOUNDATION=ROOT/"backend/foundation"
CONNECTIONS=['backend_foundation_to_root_foundation_connected','root_foundation_to_backend_foundation_connected','backend_foundation_to_frontend_foundation_connected','frontend_foundation_to_backend_foundation_connected','frontend_foundation_to_root_foundation_connected','root_foundation_to_frontend_foundation_connected']
class BackendFoundationManager:
 NAME="BACKEND FOUNDATION"; VERSION="1.2.0"
 def initialize(self): return self.health()
 def health(self):
  cp=FOUNDATION/"architecture_contract.json"
  try: contract=json.loads(cp.read_text(encoding="utf-8"))
  except (OSError,json.JSONDecodeError): contract={}
  checks={
   "foundation_package":(FOUNDATION/"__init__.py").is_file(),
   "foundation_manager_python":(FOUNDATION/"manager.py").is_file(),
   "foundation_manager_php":(FOUNDATION/"manager.php").is_file(),
   "architecture_contract":cp.is_file(),
   "architecture_contract_valid":contract.get("layer")=="backend",
   "global_ecosystem":(FOUNDATION/"global_ecosystem").is_dir(),
   "root_foundation_manager_python":(ROOT/"foundation/manager.py").is_file(),
   "root_foundation_manager_php":(ROOT/"foundation/manager.php").is_file(),
   "frontend_foundation_manager_python":(ROOT/"frontend/foundation/manager.py").is_file(),
   "frontend_foundation_manager_php":(ROOT/"frontend/foundation/manager.php").is_file()}
  for folder in CONNECTIONS:
   p=FOUNDATION/folder
   checks[folder+"_folder"]=p.is_dir()
   checks[folder+"_python"]=(p/(folder+".py")).is_file()
   checks[folder+"_php"]=(p/(folder+".php")).is_file()
  healthy=all(checks.values())
  return {"name":self.NAME,"version":self.VERSION,"status":"READY" if healthy else "INCOMPLETE","checks":checks,"healthy":healthy,"contract":contract}
 def get_global_ecosystem_manager(self):
  from .global_ecosystem.manager import GlobalEcosystemManager
  return GlobalEcosystemManager()
 def shutdown(self): return {"name":self.NAME,"status":"STOPPED"}
def get_manager(): return BackendFoundationManager()
