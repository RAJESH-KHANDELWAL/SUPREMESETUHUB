"""Metadata-only manager for AWS CLOUDFORMATION AWS API family."""
from __future__ import annotations
from typing import Any

class AwsCloudformationApiManager:
    FAMILY_ID = "cloudformation"
    PACKAGE = "aws_cloudformation_api_ecosystem"
    PROVIDER = "aws"

    def status(self) -> dict[str, Any]:
        return {"success": True, "provider": self.PROVIDER, "family_id": self.FAMILY_ID,
                "package": self.PACKAGE, "status": "API_CATALOG_ONLY",
                "connected": False, "live_connection_verified": False,
                "network_requests_enabled": False}

def get_manager() -> AwsCloudformationApiManager:
    return AwsCloudformationApiManager()

__all__ = ["AwsCloudformationApiManager", "get_manager"]
