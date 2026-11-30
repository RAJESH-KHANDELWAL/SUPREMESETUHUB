"""Product-level Google API manager; never assumes undocumented endpoints."""
from __future__ import annotations

API = {
    "provider": "google",
    "product_id": "google_play_console_reporting",
    "product_name": "Google Play Console Reporting",
    "api_folder": "google_play_console_reporting_api_ecosystem",
    "official_api_name": "Google Play Developer Reporting API",
    "api_status": "NOT_VERIFIED",
    "official_documentation_url": null,
    "verification_note": "API name carried forward from the legacy product index; verify against current official documentation before implementing methods or scopes.",
    "live_connection_verified": false
}

class GoogleProductAPIManager:
    """Expose API discovery metadata without claiming live connectivity."""
    def get_api(self):
        return dict(API)

    def status(self):
        return {"success": True, **self.get_api(), "api_calls_performed": 0}

    def is_implementable(self):
        return API["api_status"] == "VERIFIED_OFFICIAL_API"


def get_manager():
    return GoogleProductAPIManager()

__all__ = ["GoogleProductAPIManager", "get_manager", "API"]
