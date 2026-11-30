"""Canonical AWS API Ecosystem manager; metadata only, no network calls."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any
from .aws_api_ecosystem import AWS_API_ECOSYSTEM, list_aws_api_ecosystems

class AwsApiEcosystemManager:
    def status(self) -> dict[str, Any]:
        listing = list_aws_api_ecosystems()
        inventory = self.list_official_services()
        return {"success": True, "provider": "aws", "ecosystem": AWS_API_ECOSYSTEM["name"],
                "api_family_count": listing["count"], "official_reference_entry_count": inventory["count"],
                "status": "CATALOG_ONLY", "connected": False,
                "live_connection_verified": False, "network_requests_enabled": False}
    def list_families(self) -> dict[str, Any]:
        return list_aws_api_ecosystems()
    def get_family(self, family_id: str) -> dict[str, Any] | None:
        for item in AWS_API_ECOSYSTEM["children"]:
            if item["id"] == family_id:
                return dict(item)
        return None
    def list_official_services(self) -> dict[str, Any]:
        path = Path(__file__).with_name("aws_official_service_inventory.json")
        data = json.loads(path.read_text(encoding="utf-8"))
        return {"success": True, "count": len(data["entries"]), "snapshot_date": data["snapshot_date"],
                "inventory_type": data["inventory_type"], "entries": data["entries"]}

def get_manager() -> AwsApiEcosystemManager:
    return AwsApiEcosystemManager()

__all__ = ["AwsApiEcosystemManager", "get_manager"]
