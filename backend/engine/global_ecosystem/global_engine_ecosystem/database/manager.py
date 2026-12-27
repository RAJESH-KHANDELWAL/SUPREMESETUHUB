"""Backend Engine database domain manager."""
from pathlib import Path
import json


class DatabaseEngineManager:
    NAME = "BACKEND DATABASE ENGINE"
    VERSION = "1.0.0"
    COMPONENT_KEY = "database"

    def __init__(self):
        self.domain_root = Path(__file__).resolve().parent
        self.repository_root = self._find_repository_root()

    def _find_repository_root(self):
        for parent in self.domain_root.parents:
            if (parent / "backend/database/__init__.py").is_file():
                return parent
        raise RuntimeError("Repository root for Backend Engine Database could not be located")

    def status(self):
        manifest_path = self.domain_root / "module.json"
        canonical_database = self.repository_root / "backend/database"
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            valid = (
                manifest.get("module_id") == self.COMPONENT_KEY
                and manifest.get("layer") == "backend_engine"
                and manifest.get("scope") == "backend"
                and bool(manifest.get("responsibilities"))
                and bool(manifest.get("ownership_rules"))
                and isinstance(manifest.get("safety"), dict)
                and (canonical_database / "engine.py").is_file()
                and (canonical_database / "service.py").is_file()
            )
        except (OSError, json.JSONDecodeError):
            manifest, valid = {}, False
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "CONTRACT_VALIDATED" if valid else "INCOMPLETE",
            "layer": "backend_engine",
            "component": self.COMPONENT_KEY,
            "canonical_database_path": "backend/database/",
            "implementation_operations_enabled": False,
            "implementation_status": "ENGINE_DOMAIN_SCAFFOLD_ONLY",
        }


def get_manager():
    return DatabaseEngineManager()
