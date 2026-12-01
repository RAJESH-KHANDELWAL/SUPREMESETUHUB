"""DigitalOcean product-level CORE manager; official catalogue metadata only."""
from __future__ import annotations
from ..product_catalog import get_product

PRODUCT_ID = "harness-runtime"

class DigitalOceanProductCoreManager:
    def get_product(self):
        return get_product(PRODUCT_ID)
    def status(self):
        product = self.get_product()
        return {"success": product is not None, "provider": "digitalocean",
                "ecosystem_type": "core", "catalog_only": True,
                "live_connection_verified": False, "product": product}
    def health(self):
        return {"healthy": True, "mode": "metadata_only", "network_requests_enabled": False}

def get_manager():
    return DigitalOceanProductCoreManager()

__all__ = ["DigitalOceanProductCoreManager", "get_manager", "PRODUCT_ID"]
