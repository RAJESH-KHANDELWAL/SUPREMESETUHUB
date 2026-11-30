"""Apple Core registry manager backed by the official technology inventory."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any

INVENTORY_PATH = Path(__file__).with_name("official_inventory.json")

class AppleCoreRegistryManager:
    NAME = "APPLE CORE REGISTRY CORE ECOSYSTEM"
    STATUS = "OFFICIAL_CATALOG_SNAPSHOT"

    def status(self) -> dict[str, object]:
        inventory = self.list_inventory()
        return {"success": True, "name": self.NAME, "status": self.STATUS,
                "category_count": len(inventory["categories"]),
                "technology_count": inventory["technology_count"],
                "live_connection_verified": False}

    def list_inventory(self) -> dict[str, Any]:
        data = json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))
        data["technology_count"] = sum(len(category["items"]) for category in data["categories"])
        return data

def get_manager() -> AppleCoreRegistryManager:
    return AppleCoreRegistryManager()

__all__ = ["AppleCoreRegistryManager", "get_manager"]
