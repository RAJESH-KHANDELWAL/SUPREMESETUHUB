"""Backend Database Global Foundation Ecosystem manager."""
from pathlib import Path
import json


class BackendDatabaseGlobalFoundationEcosystemManager:
    NAME = "BACKEND DATABASE GLOBAL FOUNDATION ECOSYSTEM"
    VERSION = "1.1.0"
    COMPONENT = "database"
    ROOT_CONTRACT = "foundation/global_ecosystem/global_foundation_ecosystem/database/module.json"
    COUNTERPART = "infrastructure/global_ecosystem/global_infrastructure_ecosystem/database/module.json"

    def __init__(self):
        self.package_root = Path(__file__).resolve().parent
        self.repository_root = self._find_repository_root()

    def _find_repository_root(self):
        for parent in self.package_root.parents:
            if (parent / "backend" / self.ROOT_CONTRACT).is_file() and (parent / self.ROOT_CONTRACT).is_file():
                return parent
        raise RuntimeError("Repository root for Backend Database Ecosystem could not be located")

    def status(self):
        backend_path = self.repository_root / "backend/foundation/global_ecosystem/global_foundation_ecosystem/database/module.json"
        root_path = self.repository_root / self.ROOT_CONTRACT
        counterpart_path = self.repository_root / self.COUNTERPART
        try:
            backend = json.loads(backend_path.read_text(encoding="utf-8"))
            root = json.loads(root_path.read_text(encoding="utf-8"))
            valid = (
                backend.get("module_id") == self.COMPONENT
                and backend.get("layer") == "backend_foundation"
                and backend.get("scope") == "backend"
                and backend.get("root_contract") == self.ROOT_CONTRACT
                and backend.get("counterpart") == self.COUNTERPART
                and bool(backend.get("responsibilities"))
                and bool(backend.get("ownership_rules"))
                and isinstance(backend.get("safety"), dict)
                and root.get("module_id") == self.COMPONENT
                and root.get("layer") == "global_foundation"
                and root.get("scope") == "global"
                and bool(root.get("responsibilities"))
                and bool(root.get("ownership_rules"))
                and isinstance(root.get("safety"), dict)
                and counterpart_path.is_file()
            )
        except (OSError, json.JSONDecodeError):
            valid = False
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "CONTRACT_VALIDATED" if valid else "INCOMPLETE",
            "layer": "backend",
            "component": self.COMPONENT,
            "implementation_operations_enabled": False,
            "implementation_status": "CONTRACT_AND_INTEGRATION_SCAFFOLD",
            "root_contract": self.ROOT_CONTRACT,
        }


def get_manager():
    return BackendDatabaseGlobalFoundationEcosystemManager()


__all__ = ["BackendDatabaseGlobalFoundationEcosystemManager", "get_manager"]
