"""Metadata-only manager for AWS EC2 COMPUTE AWS API family."""
from __future__ import annotations
from typing import Any

class AwsEc2ComputeApiManager:
    FAMILY_ID = "ec2_compute"
    PACKAGE = "aws_ec2_compute_api_ecosystem"
    PROVIDER = "aws"

    def status(self) -> dict[str, Any]:
        return {"success": True, "provider": self.PROVIDER, "family_id": self.FAMILY_ID,
                "package": self.PACKAGE, "status": "API_CATALOG_ONLY",
                "connected": False, "live_connection_verified": False,
                "network_requests_enabled": False}

def get_manager() -> AwsEc2ComputeApiManager:
    return AwsEc2ComputeApiManager()

__all__ = ["AwsEc2ComputeApiManager", "get_manager"]
