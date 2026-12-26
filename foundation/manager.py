"""Repository-wide Foundation manager with six directional connection checks."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
DIRECTIONS=['backend_foundation_to_root_foundation_connected','root_foundation_to_backend_foundation_connected','frontend_foundation_to_root_foundation_connected','root_foundation_to_frontend_foundation_connected','backend_foundation_to_frontend_foundation_connected','frontend_foundation_to_backend_foundation_connected']
class RepositoryFoundationManager:
    NAME="REPOSITORY FOUNDATION"
    VERSION="1.1.0"
    def health(self):
        contract_path=ROOT/"foundation/architecture_contract.json"
        try: data=json.loads(contract_path.read_text(encoding="utf-8"))
        except (OSError,json.JSONDecodeError): data={}
        checks={
            "foundation_package":(ROOT/"foundation/__init__.py").is_file(),
            "foundation_manager_py":(ROOT/"foundation/manager.py").is_file(),
            "foundation_manager_php":(ROOT/"foundation/manager.php").is_file(),
            "architecture_contract":contract_path.is_file(),
            "backend_foundation_python":(ROOT/"backend/foundation/manager.py").is_file(),
            "backend_foundation_php":(ROOT/"backend/foundation/manager.php").is_file(),
            "frontend_foundation_python":(ROOT/"frontend/foundation/manager.py").is_file(),
            "frontend_foundation_php":(ROOT/"frontend/foundation/manager.php").is_file(),
        }
        for folder in DIRECTIONS:
            p=ROOT/"foundation"/folder
            checks[folder+"_folder"]=p.is_dir()
            checks[folder+"_python"]=(p/(folder+".py")).is_file()
            checks[folder+"_php"]=(p/(folder+".php")).is_file()
        checks["contract_has_three_layers"]=set(data.get("layers",{}))=={"repository","backend","frontend"}
        healthy=all(checks.values())
        return {"name":self.NAME,"version":self.VERSION,"status":"READY" if healthy else "INCOMPLETE","checks":checks,"healthy":healthy,"contract":data}
def get_manager(): return RepositoryFoundationManager()
