"""Product-level Google Core manager. Metadata only; no live provider calls."""
from __future__ import annotations

PRODUCT = {
    "provider": "google",
    "product_id": "firebase_app_distribution",
    "product_name": "Firebase App Distribution",
    "category": "APP_TESTING_AND_DISTRIBUTION",
    "core_folder": "google_firebase_app_distribution_core_ecosystem",
    "api_folder": "google_firebase_app_distribution_api_ecosystem",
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
