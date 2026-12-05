"""Product metadata and readiness service; no provider API calls are made."""
from . import _manifest


class ProductCoreService:
    def describe(self) -> dict:
        return dict(_manifest())

    def readiness(self) -> dict:
        manifest = self.describe()
        return {
            "product_id": manifest["product_id"],
            "catalog_ready": True,
            "live_connection": False,
            "status": "ADAPTER_NOT_VERIFIED",
        }
