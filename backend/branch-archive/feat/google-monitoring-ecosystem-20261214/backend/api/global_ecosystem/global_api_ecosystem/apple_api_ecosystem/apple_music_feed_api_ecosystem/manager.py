"""Generic catalogue-only manager for a documented Apple API/SDK family."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
INVENTORY_PATH = ROOT / "official_api_inventory.json"


class AppleSDKFamilyManager:
    NAME = "APPLE API / SDK FAMILY"
    STATUS = "DOCUMENTATION_CATALOG_ONLY"

    def _entry(self) -> dict[str, Any]:
        folder = Path(__file__).resolve().parent.name
        data = json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))
        return next(item for item in data["entries"] if item["folder"] == folder)

    def status(self) -> dict[str, object]:
        entry = self._entry()
        return {
            "success": True,
            "ecosystem_id": entry["id"],
            "name": entry["name"],
            "family_kind": entry["kind"],
            "transport": entry["transport"],
            "status": self.STATUS,
            "official_docs": entry["official_docs"],
            "live_connection_verified": False,
            "api_calls_performed": 0,
        }


def get_manager() -> AppleSDKFamilyManager:
    return AppleSDKFamilyManager()


__all__ = ["AppleSDKFamilyManager", "get_manager"]
