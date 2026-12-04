"""Metadata-only manager for AWS CLOUDTRAIL AWS API family."""
from __future__ import annotations
from typing import Any

class AwsCloudtrailApiManager:
    FAMILY_ID = "cloudtrail"
    PACKAGE = "aws_cloudtrail_api_ecosystem"
    PROVIDER = "aws"

    def status(self) -> dict[str, Any]:
        return {"success": True, "provider": self.PROVIDER, "family_id": self.FAMILY_ID,
                "package": self.PACKAGE, "status": "API_CATALOG_ONLY",
                "connected": False, "live_connection_verified": False,
                "network_requests_enabled": False}

def get_manager() -> AwsCloudtrailApiManager:
    return AwsCloudtrailApiManager()

__all__ = ["AwsCloudtrailApiManager", "get_manager"]
