"""Root manager for the Global Entity Relationships API Ecosystem."""

from __future__ import annotations

from importlib import import_module
from typing import Any

from .category_loader import inspect_category_packages
from .architecture.manager import get_manager as get_architecture_foundation_manager
from .integration.core_adapter import (
    CoreIntegrationUnavailable,
    integration_status,
)


class GlobalEntityRelationshipsAPIManager:
    def categories(self) -> list[dict[str, Any]]:
        inventory = inspect_category_packages()
        result = []
        for item in inventory["categories"]:
            directory = item["directory"]
            try:
                module = import_module(f".{directory}.manager", __package__)
                result.append(module.get_manager().status())
            except (ImportError, AttributeError, LookupError) as exc:
                result.append({"directory": directory, "success": False, "error": str(exc)})
        return result

    def status(self) -> dict[str, Any]:
        records = self.categories()
        try:
            core = integration_status()
        except CoreIntegrationUnavailable as exc:
            core = {"success": False, "integration": "UNAVAILABLE", "error": str(exc)}
        return {
            "success": all(item.get("success") for item in records) and core.get("success", False),
            "ecosystem_id": "GLOBAL-ENTITY-RELATIONSHIPS-API-ECOSYSTEM",
            "category_count": len(records),
            "categories_with_data_managers": sum(bool(item.get("success")) for item in records),
            "write_api_enabled": False,
            "authentication_middleware_connected": False,
            "live_external_integration_verified": False,
            "core_integration": core,
            "architecture_foundation": get_architecture_foundation_manager().status(),
        }

    def catalog(self, directory: str) -> dict[str, Any]:
        module = import_module(f".{directory}.manager", __package__)
        return module.get_manager().catalog()


def get_manager() -> GlobalEntityRelationshipsAPIManager:
    return GlobalEntityRelationshipsAPIManager()


__all__ = ["GlobalEntityRelationshipsAPIManager", "get_manager"]
