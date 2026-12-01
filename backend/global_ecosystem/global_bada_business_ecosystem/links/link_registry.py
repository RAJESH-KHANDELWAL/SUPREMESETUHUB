"""Load the shared Bada Business link registry JSON."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any

REGISTRY_PATH = Path(__file__).with_name("bada_business_link_registry.json")

def get_link_registry() -> dict[str, Any]:
    """Return the full canonical link registry."""
    with REGISTRY_PATH.open("r", encoding="utf-8") as stream:
        return json.load(stream)

def list_all_links() -> list[dict[str, Any]]:
    """Flatten all link groups into a new list."""
    registry = get_link_registry()
    return [
        dict(link)
        for group in registry.get("groups", [])
        for link in group.get("links", [])
    ]

def get_link(link_id: str) -> dict[str, Any] | None:
    """Find a link by its stable ID."""
    normalized = link_id.strip().lower()
    return next((link for link in list_all_links() if link.get("id") == normalized), None)

def list_links_by_group(group_id: str) -> list[dict[str, Any]]:
    """Return links in one group."""
    registry = get_link_registry()
    group = next((item for item in registry.get("groups", []) if item.get("group_id") == group_id), None)
    return [dict(link) for link in group.get("links", [])] if group else []
