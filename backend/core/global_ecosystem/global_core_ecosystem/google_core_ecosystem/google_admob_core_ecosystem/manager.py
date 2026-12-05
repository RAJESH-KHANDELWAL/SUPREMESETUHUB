"""Product-level Google AdMob Core manager; catalog metadata only."""
from __future__ import annotations

import json

PRODUCT = json.loads(
    '{"provider":"google","product_id":"google_admob","product_name":"Google AdMob",'
    '"category":"MOBILE_ADVERTISING","core_folder":"google_admob_core_ecosystem",'
    '"api_folder":"google_admob_api_ecosystem","registration_status":"CATALOG_REGISTERED",'
    '"live_connection_verified":false}'
)


class GoogleAdMobCoreManager:
    def get_product(self) -> dict:
        return dict(PRODUCT)

    def status(self) -> dict:
        return {"success": True, **self.get_product()}

    def capabilities(self) -> dict:
        return {
            "success": True,
            "product_id": PRODUCT["product_id"],
            "declared": [],
            "note": "Catalog registration does not imply executable capabilities.",
        }


def get_manager() -> GoogleAdMobCoreManager:
    return GoogleAdMobCoreManager()


__all__ = ["GoogleAdMobCoreManager", "get_manager", "PRODUCT"]
