"""Apple official offerings inventory manager (catalog only)."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

INVENTORY_PATH = Path(__file__).with_name("official_offerings_inventory.json")


class AppleOfficialOfferingsManager:
    NAME = "APPLE OFFICIAL OFFERINGS CORE ECOSYSTEM"
    STATUS = "OFFICIAL_SOURCE_CATALOG"

    def list_inventory(self) -> dict[str, Any]:
        return json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))

    def list_categories(self) -> list[dict[str, Any]]:
        return self.list_inventory()["categories"]

    def get_category(self, category_id: str) -> dict[str, Any] | None:
        normalized = category_id.strip().lower()
        if not normalized:
            return None
        return next(
            (item for item in self.list_categories() if item["id"] == normalized),
            None,
        )

    def list_offerings(self, category_id: str | None = None) -> list[dict[str, Any]]:
        categories = self.list_categories()
        if category_id is not None:
            category = self.get_category(category_id)
            return [] if category is None else category["items"]
        return [item for category in categories for item in category["items"]]

    def get_offering(self, offering_id: str) -> dict[str, Any] | None:
        normalized = offering_id.strip().lower()
        if not normalized:
            return None
        return next(
            (item for item in self.list_offerings() if item["id"] == normalized),
            None,
        )

    def status(self) -> dict[str, object]:
        data = self.list_inventory()
        actual_count = sum(len(category["items"]) for category in data["categories"])
        return {
            "success": actual_count == data["offering_count"],
            "name": self.NAME,
            "status": self.STATUS,
            "category_count": len(data["categories"]),
            "offering_count": actual_count,
            "inventory_count_matches": actual_count == data["offering_count"],
            "live_connection_verified": False,
            "api_calls_performed": 0,
        }


def get_manager() -> AppleOfficialOfferingsManager:
    return AppleOfficialOfferingsManager()


__all__ = ["AppleOfficialOfferingsManager", "get_manager"]
