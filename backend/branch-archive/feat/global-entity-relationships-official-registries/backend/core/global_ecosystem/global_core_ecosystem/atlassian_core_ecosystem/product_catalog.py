"""Atlassian family-level offering inventory; not an API availability assertion."""
from __future__ import annotations
from copy import deepcopy
from typing import Any
from .catalog import get_atlassian_core_catalog

def list_atlassian_offerings() -> list[dict[str, Any]]:
    rows = []
    for module in get_atlassian_core_catalog()["children"]:
        rows.append({"id": module["ecosystem_id"], "name": module["name"], "family": module["ecosystem_id"].removeprefix("ATLASSIAN-").removesuffix("-CORE-ECOSYSTEM"), "core_module": module["core_module"], "api_catalog_ref": module["api_catalog_ref"], "capabilities": list(module["capabilities"]), "domains": list(module["domains"]), "platform": module.get("platform"), "status": module.get("status"), "lifecycle_status": module.get("lifecycle_status"), "end_of_sales_date": module.get("end_of_sales_date"), "new_customer_sales_end_date": module.get("new_customer_sales_end_date"), "end_of_support_date": module.get("end_of_support_date"), "migration_complete_date": module.get("migration_complete_date"), "migration_targets": list(module.get("migration_targets", [])), "api_available": module.get("api_available"), "live_connection_verified": False})
    return rows

def atlassian_offerings_summary() -> dict[str, Any]:
    items = list_atlassian_offerings()
    return {"success": True, "provider": "atlassian", "count": len(items), "api_available_count": sum(item["api_available"] is True for item in items), "live_connections_verified": 0, "offerings": items}
