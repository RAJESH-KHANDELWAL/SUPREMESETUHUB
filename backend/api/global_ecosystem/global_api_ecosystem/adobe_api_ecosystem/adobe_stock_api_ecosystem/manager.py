"""Adobe Stock API family contract manager; metadata only, no network calls."""
import json
from pathlib import Path

class AdobeStockApiManager:
    def get_metadata(self):
        contract = json.loads((Path(__file__).parent / "api_contract.json").read_text(encoding="utf-8"))
        if contract.get("provider") != "adobe" or contract.get("family_id") != "stock":
            raise ValueError("ADOBE_STOCK_API_CONTRACT_IDENTITY_MISMATCH")
        catalog = contract.get("endpoint_catalog")
        if not isinstance(catalog, list):
            raise ValueError("ADOBE_STOCK_ENDPOINT_CATALOG_MUST_BE_A_LIST")
        if contract.get("endpoint_catalog_count") != len(catalog):
            raise ValueError("ADOBE_STOCK_ENDPOINT_COUNT_MISMATCH")
        return {
            **contract,
            "endpoint_catalog_count": len(catalog),
            "authentication_configured": False,
            "api_calls_performed": 0,
            "live_connection_verified": False,
            "entitlement_verified": False,
        }

    def status(self):
        return {"success": True, **self.get_metadata()}

    def is_implementable(self):
        metadata = self.get_metadata()
        return bool(metadata.get("entitlement_verified")) and bool(metadata.get("endpoint_catalog"))

def get_manager():
    return AdobeStockApiManager()

__all__ = ["AdobeStockApiManager", "get_manager"]
