"""Read-only manager for Individual Relationships CORE Ecosystem."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any
from .ecosystem_config import ECOSYSTEM_ID, CATEGORY_KEY

ROOT = Path(__file__).resolve().parent

def get_catalog() -> dict[str, Any]:
    manifest = json.loads((ROOT / "ecosystem_manifest.json").read_text(encoding="utf-8"))
    return {"ecosystem_id": ECOSYSTEM_ID, "category_key": CATEGORY_KEY, "category_name": manifest["category_name"], "domain_areas": manifest["domain_areas"], "responsibilities": manifest["responsibilities"]}

class IndividualRelationshipsCoreManager:
    def status(self) -> dict[str, Any]:
        catalog = get_catalog()
        return {"success": True, **catalog, "status": "CORE_CATALOG_ONLY", "live_connection_verified": False, "persistence_enabled": False}

def get_manager() -> IndividualRelationshipsCoreManager:
    return IndividualRelationshipsCoreManager()

__all__ = ["IndividualRelationshipsCoreManager", "get_manager", "get_catalog"]
