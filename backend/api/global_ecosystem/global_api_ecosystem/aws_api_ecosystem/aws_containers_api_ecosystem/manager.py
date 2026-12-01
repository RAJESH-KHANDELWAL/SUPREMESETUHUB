"""Metadata-only manager for AWS CONTAINERS AWS API family."""
from __future__ import annotations
from typing import Any

class AwsContainersApiManager:
    FAMILY_ID = "containers"
    PACKAGE = "aws_containers_api_ecosystem"
    PROVIDER = "aws"

    def status(self) -> dict[str, Any]:
        return {"success": True, "provider": self.PROVIDER, "family_id": self.FAMILY_ID,
                "package": self.PACKAGE, "status": "API_CATALOG_ONLY",
                "connected": False, "live_connection_verified": False,
                "network_requests_enabled": False}

def get_manager() -> AwsContainersApiManager:
    return AwsContainersApiManager()

__all__ = ["AwsContainersApiManager", "get_manager"]
