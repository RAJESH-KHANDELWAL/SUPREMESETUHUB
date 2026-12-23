"""BACKEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_ROOT_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED connection check."""
from pathlib import Path
import json
AREA="py"
DIRECTION="backend_to_root"
NAME="BACKEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_ROOT_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED"
def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (parent/"infrastructure/global_ecosystem/global_infrastructure_ecosystem").is_dir() and (parent/"backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem").is_dir(): return parent
    raise RuntimeError("Repository root containing both Global Infrastructure Ecosystems was not found")
def connect():
    root=repository_root()
    checks={
      "root_global_infrastructure_ecosystem":(root/"infrastructure/global_ecosystem/global_infrastructure_ecosystem").is_dir(),
      "backend_global_infrastructure_ecosystem":(root/"backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem").is_dir(),
      "backend_global_infrastructure_manager_python":(root/"backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py").is_file(),
      "backend_global_infrastructure_manager_php":(root/"backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php").is_file(),
    }
    return {"name":NAME,"area":AREA,"direction":DIRECTION,"checks":checks,"connected":all(checks.values())}
if __name__=="__main__":
    report=connect(); print(json.dumps(report,indent=2)); raise SystemExit(0 if report["connected"] else 1)
