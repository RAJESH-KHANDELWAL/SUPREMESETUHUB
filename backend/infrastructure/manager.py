"""Backend Infrastructure structural health manager."""
from pathlib import Path
CONNECTIONS = (
    "backend_infrastructure_to_root_infrastructure_connected",
    "root_infrastructure_to_backend_infrastructure_connected",
    "frontend_infrastructure_to_root_infrastructure_connected",
    "root_infrastructure_to_frontend_infrastructure_connected",
    "backend_infrastructure_to_frontend_infrastructure_connected",
    "frontend_infrastructure_to_backend_infrastructure_connected",
)
class BackendInfrastructureManager:
    NAME="BACKEND INFRASTRUCTURE"
    VERSION="1.3.0"
    def __init__(self):
        self.root=Path(__file__).resolve().parent
        self.global_root=self.root/"global_ecosystem"
        self.ecosystem=self.global_root/"global_infrastructure_ecosystem"
        self.modules=self.ecosystem/"modules"
    def health(self):
        required=("__init__.py","controller.py","repository.py","service.py","hostinger_catalog.py")
        checks={f"canonical_module_{n}":(self.modules/n).is_file() for n in required}
        checks["root_compatibility_package"]=(self.root/"__init__.py").is_file()
        checks["global_ecosystem_entry_manager"]=(self.global_root/"manager.py").is_file()
        checks["global_ecosystem_manager"]=(self.ecosystem/"manager.py").is_file()
        checks["global_ecosystem_manager_php"]=(self.ecosystem/"manager.php").is_file()
        bg=self.root.parent/"global_ecosystem"
        checks["backend_global_hostinger_api"]=(bg/"global_hosting_ecosystem/hostinger_api.py").is_file()
        checks["backend_global_nsfwinfra"]=(bg/"nsfwinfra_ecosystem/nsfwinfra.py").is_file()
        for folder in CONNECTIONS:
            base=self.root/folder
            checks[f"{folder}_directory"]=base.is_dir()
            checks[f"{folder}_python"]=(base/f"{folder}.py").is_file()
            checks[f"{folder}_php"]=(base/f"{folder}.php").is_file()
        report=None
        if checks["global_ecosystem_manager"]:
            try:
                from .global_ecosystem.global_infrastructure_ecosystem.manager import get_manager
                report=get_manager().health()
                checks["global_ecosystem_healthy"]=bool(report.get("healthy"))
            except Exception as exc:
                checks["global_ecosystem_healthy"]=False
                report={"error":str(exc)}
        else: checks["global_ecosystem_healthy"]=False
        healthy=all(checks.values())
        return {"name":self.NAME,"version":self.VERSION,"status":"READY" if healthy else "INCOMPLETE",
                "expected_connection_count":len(CONNECTIONS),
                "present_connection_count":sum(all(checks.get(f"{f}_{suffix}",False) for suffix in ("directory","python","php")) for f in CONNECTIONS),
                "expected_domain_count":(report or {}).get("expected_domain_count",0),
                "present_domain_count":(report or {}).get("present_domain_count",0),
                "expected_global_package_count":(report or {}).get("expected_global_package_count",0),
                "present_global_package_count":(report or {}).get("present_global_package_count",0),
                "checks":checks,"ecosystem":report,"healthy":healthy,"provider_operations_enabled":False}
def get_manager(): return BackendInfrastructureManager()
if __name__=="__main__":
    import json
    result=get_manager().health()
    print(json.dumps(result,indent=2))
    raise SystemExit(0 if result["healthy"] else 1)
