"""Backend File Manager Global Foundation Ecosystem manager."""
from pathlib import Path
import json


class BackendFileManagerGlobalFoundationEcosystemManager:
    NAME = "BACKEND FILE MANAGER GLOBAL FOUNDATION ECOSYSTEM"
    VERSION = "1.1.0"
    COMPONENT = "file_manager"

    def __init__(self):
        self.package_root = Path(__file__).resolve().parent
        self.repository_root = self._find_repository_root()

    def _find_repository_root(self):
        for parent in self.package_root.parents:
            if (parent / "foundation/global_ecosystem/global_foundation_ecosystem/file_manager/module.json").is_file():
                return parent
        raise RuntimeError("Repository root for Backend File Manager Ecosystem could not be located")

    def status(self):
        backend_path = self.repository_root / "backend/foundation/global_ecosystem/global_foundation_ecosystem/file_manager/module.json"
        root_path = self.repository_root / "foundation/global_ecosystem/global_foundation_ecosystem/file_manager/module.json"
        try:
            backend = json.loads(backend_path.read_text(encoding="utf-8"))
            root = json.loads(root_path.read_text(encoding="utf-8"))
            valid = (
                backend.get("module_id") == self.COMPONENT
                and backend.get("layer") == "backend_foundation"
                and backend.get("scope") == "backend"
                and backend.get("root_contract") == "foundation/global_ecosystem/global_foundation_ecosystem/file_manager/module.json"
                and root.get("module_id") == self.COMPONENT
                and bool(backend.get("responsibilities"))
                and bool(backend.get("ownership_rules"))
                and isinstance(backend.get("safety"), dict)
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
            "root_contract": "foundation/global_ecosystem/global_foundation_ecosystem/file_manager/module.json",
        }


def get_manager():
    return BackendFileManagerGlobalFoundationEcosystemManager()
