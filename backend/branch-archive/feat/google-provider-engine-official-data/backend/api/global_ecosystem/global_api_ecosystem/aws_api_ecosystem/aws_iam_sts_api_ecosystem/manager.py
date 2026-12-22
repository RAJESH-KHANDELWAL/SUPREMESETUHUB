"""Metadata-only manager for AWS IAM AND STS AWS API family."""
from __future__ import annotations
from typing import Any

class AwsIamStsApiManager:
    FAMILY_ID = "iam_sts"
    PACKAGE = "aws_iam_sts_api_ecosystem"
    PROVIDER = "aws"

    def status(self) -> dict[str, Any]:
        return {"success": True, "provider": self.PROVIDER, "family_id": self.FAMILY_ID,
                "package": self.PACKAGE, "status": "API_CATALOG_ONLY",
                "connected": False, "live_connection_verified": False,
                "network_requests_enabled": False}

def get_manager() -> AwsIamStsApiManager:
    return AwsIamStsApiManager()

__all__ = ["AwsIamStsApiManager", "get_manager"]
