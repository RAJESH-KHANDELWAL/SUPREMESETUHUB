"""API manager facade over the canonical Bada Business CORE link registry."""
from __future__ import annotations
from typing import Any
from backend.core.global_ecosystem.global_core_ecosystem.global_bada_business_core_ecosystem.manager import (
    get_link_catalog as core_get_link_catalog,
    get_link_by_id as core_get_link_by_id,
    list_group_links as core_list_group_links,
    validate_link_catalog as core_validate_link_catalog,
)

ECOSYSTEM_ID = "GLOBAL_BADA_BUSINESS_API_ECOSYSTEM"

def get_link_catalog() -> dict[str, Any]:
    result = core_get_link_catalog()
    return {**result, "ecosystem_id": ECOSYSTEM_ID, "data_owner": "GLOBAL_BADA_BUSINESS_CORE_ECOSYSTEM"}

def get_link_by_id(link_id: str) -> dict[str, Any] | None:
    return core_get_link_by_id(link_id)

def list_group_links(group_id: str) -> list[dict[str, Any]]:
    return core_list_group_links(group_id)

def validate_link_catalog() -> dict[str, Any]:
    return core_validate_link_catalog()
