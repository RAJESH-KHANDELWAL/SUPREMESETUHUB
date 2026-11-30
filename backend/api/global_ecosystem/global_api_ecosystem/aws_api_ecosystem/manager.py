"""Canonical AWS API Ecosystem manager; metadata only, no network calls."""
from __future__ import annotations
from typing import Any
from .aws_api_ecosystem import AWS_API_ECOSYSTEM, list_aws_api_ecosystems

class AwsApiEcosystemManager:
    def status(self) -> dict[str, Any]:
        listing = list_aws_api_ecosystems()
        return {"success": True, "provider": "aws", "ecosystem": AWS_API_ECOSYSTEM["name"],
                "api_family_count": listing["count"], "status": "CATALOG_ONLY",
                "connected": False, "live_connection_verified": False,
                "network_requests_enabled": False}
    def list_families(self) -> dict[str, Any]:
        return list_aws_api_ecosystems()
    def get_family(self, family_id: str) -> dict[str, Any] | None:
        for item in AWS_API_ECOSYSTEM["children"]:
            if item["id"] == family_id:
                return dict(item)
        return None

def get_manager() -> AwsApiEcosystemManager:
    return AwsApiEcosystemManager()

__all__ = ["AwsApiEcosystemManager", "get_manager"]
