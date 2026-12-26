"""Backend Core Global Foundation Ecosystem contract manager."""
from pathlib import Path
import json


class BackendCoreGlobalFoundationEcosystemManager:
    NAME = "BACKEND CORE GLOBAL FOUNDATION ECOSYSTEM"
    VERSION = "1.1.0"
    COMPONENT = "core"

    def __init__(self):
        self.package_root = Path(__file__).resolve().parent
        self.domain_root = self.package_root.parents[1]
        self.repository_root = self._find_repository_root()

    def _find_repository_root(self):
        for parent in self.package_root.parents:
            if (parent / "foundation/global_ecosystem/global_foundation_ecosystem/core/module.json").is_file():
                return parent
        raise RuntimeError("Repository root for Backend Core Ecosystem could not be located")

    def status(self):
        backend_manifest_path = self.domain_root / "module.json"
        root_manifest_path = self.repository_root / "foundation/global_ecosystem/global_foundation_ecosystem/core/module.json"
        try:
            backend_manifest = json.loads(backend_manifest_path.read_text(encoding="utf-8"))
            root_manifest = json.loads(root_manifest_path.read_text(encoding="utf-8"))
            valid = (
                backend_manifest.get("module_id") == self.COMPONENT
                and backend_manifest.get("layer") == "backend_foundation"
                and backend_manifest.get("scope") == "backend"
                and root_manifest.get("module_id") == self.COMPONENT
                and backend_manifest.get("root_contract") == "foundation/global_ecosystem/global_foundation_ecosystem/core/module.json"
                and bool(backend_manifest.get("responsibilities"))
                and bool(backend_manifest.get("ownership_rules"))
                and isinstance(backend_manifest.get("safety"), dict)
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
            "root_contract": str(root_manifest_path),
        }


def get_manager():
    return BackendCoreGlobalFoundationEcosystemManager()
