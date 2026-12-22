"""Product-aware Adobe Core manager shared by the 71 unmapped catalog folders."""
from __future__ import annotations
import json
from pathlib import Path

class AdobeUnmappedProductManager:
    """Resolve this folder's own catalog record; never calls Adobe APIs."""
    def __init__(self) -> None:
        self.package_directory = Path(__file__).resolve().parent.name
        self.root = Path(__file__).resolve().parent.parent
        report_path = self.root / "ADOBE_CORE_PACKAGE_RECONCILIATION.json"
        report = json.loads(report_path.read_text(encoding="utf-8"))
        matches = [item for item in report.get("unmapped_scaffolds", []) if item.get("package_directory") == self.package_directory]
        if len(matches) != 1:
            raise ValueError(f"ADOBE_PRODUCT_RECORD_NOT_UNIQUE: {self.package_directory}")
        self.product = matches[0]

    def get_metadata(self) -> dict:
        return {**self.product, "provider": "Adobe", "implementation_status": "METADATA_ADAPTER_ONLY", "api_status": "NOT_ASSESSED", "live_connection_verified": False}

    def get_readiness(self) -> dict:
        return {"success": True, "package_directory": self.package_directory, "metadata_ready": True, "integration_ready": False, "status": "DISCOVERY_ONLY", "blockers": ["Product-specific Adobe API documentation and entitlement are not verified", "No authenticated Adobe connection is configured"]}

def get_manager() -> AdobeUnmappedProductManager:
    return AdobeUnmappedProductManager()

__all__ = ["AdobeUnmappedProductManager", "get_manager"]
