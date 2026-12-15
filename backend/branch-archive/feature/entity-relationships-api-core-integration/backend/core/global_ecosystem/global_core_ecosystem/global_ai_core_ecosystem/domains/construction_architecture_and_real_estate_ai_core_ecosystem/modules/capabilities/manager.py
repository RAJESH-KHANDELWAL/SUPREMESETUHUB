"""Capabilities module manager for Construction Architecture and Real Estate AI."""
from pathlib import Path
import json
MODULE_ID = "capabilities"
DOMAIN_ID = "CONSTRUCTION_ARCHITECTURE_AND_REAL_ESTATE_AI"
LAYER = "CORE"
CATALOG_PATH = Path(__file__).with_name("module.json")

def load_catalog():
    data = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    if data.get("module_id") != MODULE_ID or data.get("domain_id") != DOMAIN_ID:
        raise ValueError("CORE module catalog identity mismatch")
    return data

class ModuleManager:
    """Read-only module contract manager; it does not execute AI workloads."""
    def status(self):
        data = load_catalog()
        return {"success": True, "layer": LAYER, "domain_id": DOMAIN_ID,
                "module_id": MODULE_ID, "status": data["status"], "metadata_only": True}
    def get_metadata(self):
        return load_catalog()
    def validate(self):
        data = load_catalog()
        required = ("module_id", "domain_id", "purpose", "status")
        return {"valid": all(bool(data.get(key)) for key in required), "missing": [key for key in required if not data.get(key)]}

def get_manager():
    return ModuleManager()

__all__ = ["ModuleManager", "get_manager", "load_catalog", "MODULE_ID", "DOMAIN_ID"]
