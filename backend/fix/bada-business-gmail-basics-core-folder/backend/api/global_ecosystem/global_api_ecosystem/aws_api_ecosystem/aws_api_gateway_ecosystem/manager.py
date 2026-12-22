"""Metadata-only manager for AWS API GATEWAY AWS API family."""
from __future__ import annotations
from typing import Any

class AwsApiGatewayApiManager:
    FAMILY_ID = "api_gateway"
    PACKAGE = "aws_api_gateway_ecosystem"
    PROVIDER = "aws"

    def status(self) -> dict[str, Any]:
        return {"success": True, "provider": self.PROVIDER, "family_id": self.FAMILY_ID,
                "package": self.PACKAGE, "status": "API_CATALOG_ONLY",
                "connected": False, "live_connection_verified": False,
                "network_requests_enabled": False}

def get_manager() -> AwsApiGatewayApiManager:
    return AwsApiGatewayApiManager()

__all__ = ["AwsApiGatewayApiManager", "get_manager"]
