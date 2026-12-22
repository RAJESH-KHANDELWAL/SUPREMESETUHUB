"""Public entry point for GLOBAL ENGINE ECOSYSTEM."""
from __future__ import annotations

from .catalog import (
    ROOT, ROOT_ID, CATEGORIES, PROVIDER_ECOSYSTEMS,
    get_catalog, get_category_catalog, get_provider_catalog,
)
from .manager import EcosystemManager, GlobalEcosystemManager
from .models import EcosystemIdentity
from .registry import GlobalEcosystemRegistry

LAYER = "ENGINE"
ECOSYSTEM_ID = ROOT_ID
ECOSYSTEM_NAME = ROOT["name"]

_manager: GlobalEcosystemManager | None = None


def _get_manager() -> GlobalEcosystemManager:
    global _manager
    if _manager is None:
        _manager = GlobalEcosystemManager()
    return _manager


def status():
    """Return ENGINE layer status and canonical root identity."""
    result = _get_manager().status()
    result["ecosystem_id"] = ECOSYSTEM_ID
    result["ecosystem"] = ECOSYSTEM_NAME
    result["name"] = ECOSYSTEM_NAME
    return result


def tree():
    """Return the ENGINE hierarchy rooted at GLOBAL ENGINE ECOSYSTEM."""
    result = _get_manager().tree()
    root = result.get("tree") if isinstance(result, dict) else None
    return {
        "success": bool(result.get("success")) if isinstance(result, dict) else False,
        "id": ECOSYSTEM_ID,
        "name": ECOSYSTEM_NAME,
        "children": [root] if root else [],
        "tree": root,
    }


def list_modules():
    """List the ENGINE root and its direct category modules."""
    records = _get_manager().list().get("ecosystems", [])
    items = [
        item for item in records
        if item.get("ecosystem_id") == ECOSYSTEM_ID
        or item.get("parent_id") == ECOSYSTEM_ID
    ]
    return {"success": True, "count": len(items), "items": items}


def get_module(module_id: str):
    """Resolve an ENGINE ecosystem record by ID or exact name."""
    item = _get_manager().get(module_id)
    if item is None:
        return {"success": False, "error": "MODULE_NOT_FOUND", "item": None}
    return {"success": True, "item": item}


__all__ = [
    "LAYER", "ECOSYSTEM_ID", "ECOSYSTEM_NAME", "ROOT_ID", "ROOT",
    "CATEGORIES", "PROVIDER_ECOSYSTEMS", "EcosystemIdentity",
    "GlobalEcosystemRegistry", "EcosystemManager", "GlobalEcosystemManager",
    "get_catalog", "get_category_catalog", "get_provider_catalog",
    "status", "tree", "list_modules", "get_module",
]
