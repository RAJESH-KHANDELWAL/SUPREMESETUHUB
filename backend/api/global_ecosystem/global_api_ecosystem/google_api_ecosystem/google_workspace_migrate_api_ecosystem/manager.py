"""Product-level Google API manager; never assumes undocumented endpoints."""
from __future__ import annotations

API = {
    "provider": "google",
    "product_id": "google_workspace_migrate",
    "product_name": "Google Workspace Migrate",
    "api_folder": "google_workspace_migrate_api_ecosystem",
    "official_api_name": null,
    "api_status": "NO_OFFICIAL_API_RECORDED",
    "official_documentation_url": null,
    "verification_note": "No official API is recorded in the legacy product index; do not invent endpoints or scopes.",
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
