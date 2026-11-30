"""Product-level Google Core manager. Metadata only; no live provider calls."""
from __future__ import annotations

PRODUCT = {
    "provider": "google",
    "product_id": "google_play_console_reporting",
    "product_name": "Google Play Console Reporting",
    "category": "APP_DISTRIBUTION_AND_REPORTING",
    "core_folder": "google_play_console_reporting_core_ecosystem",
    "api_folder": "google_play_console_reporting_api_ecosystem",
    "registration_status": "CATALOG_REGISTERED",
    "live_connection_verified": false
}

class GoogleProductCoreManager:
    """Expose canonical product identity and Core registration metadata."""
    def get_product(self):
        return dict(PRODUCT)

    def status(self):
        return {"success": True, **self.get_product()}

    def capabilities(self):
        return {"success": True, "product_id": PRODUCT["product_id"], "declared": [], "note": "No executable capability is implied by catalog registration."}


def get_manager():
    return GoogleProductCoreManager()

__all__ = ["GoogleProductCoreManager", "get_manager", "PRODUCT"]
