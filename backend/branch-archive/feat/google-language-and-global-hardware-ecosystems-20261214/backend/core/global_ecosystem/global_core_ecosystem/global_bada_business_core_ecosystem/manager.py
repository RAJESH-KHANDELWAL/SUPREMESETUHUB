"""CORE manager for the Bada Business provider link catalogue.

CORE owns a read-only view of provider link metadata. Canonical records remain
in backend/global_ecosystem/global_bada_business_ecosystem/links/.
"""
from __future__ import annotations
from typing import Any
from backend.global_ecosystem.global_bada_business_ecosystem.links.link_registry import (
    get_link_registry,
    list_all_links,
    get_link,
    list_links_by_group,
)

ECOSYSTEM_ID = "GLOBAL_BADA_BUSINESS_CORE_ECOSYSTEM"

def get_link_catalog() -> dict[str, Any]:
    registry = get_link_registry()
    links = list_all_links()
    return {
        "success": True,
        "ecosystem_id": ECOSYSTEM_ID,
        "source_registry": registry.get("ecosystem_id"),
        "status": registry.get("status"),
        "provider": registry.get("provider"),
        "group_count": len(registry.get("groups", [])),
        "link_count": len(links),
        "groups": registry.get("groups", []),
        "links": links,
        "verification_policy": registry.get("verification_policy"),
    }

def get_link_by_id(link_id: str) -> dict[str, Any] | None:
    return get_link(link_id)

def list_group_links(group_id: str) -> list[dict[str, Any]]:
    return list_links_by_group(group_id)

def validate_link_catalog() -> dict[str, Any]:
    links = list_all_links()
    ids = [item.get("id") for item in links]
    invalid = [
        item.get("id") for item in links
        if not isinstance(item.get("url"), str)
        or not item["url"].startswith("https://")
        or not item.get("id")
    ]
    duplicates = sorted({item for item in ids if ids.count(item) > 1})
    return {
        "success": not invalid and not duplicates,
        "link_count": len(links),
        "unique_id_count": len(set(ids)),
        "invalid_link_ids": invalid,
        "duplicate_ids": duplicates,
    }
