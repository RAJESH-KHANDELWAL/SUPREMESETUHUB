"""Product-level Gmail API metadata backed by Google's official API reference."""
from __future__ import annotations

API = {
    "provider": "google",
    "product_id": "gmail",
    "product_name": "Gmail",
    "api_folder": "google_gmail_api_ecosystem",
    "official_api_name": "Gmail API",
    "api_status": "VERIFIED_OFFICIAL_API",
    "implementation_status": "OAUTH_SEND_ADAPTER_IMPLEMENTED",
    "official_documentation_url": "https://developers.google.com/workspace/gmail/api/reference/rest",
    "official_guides_url": "https://developers.google.com/workspace/gmail/api/guides",
    "official_scopes_url": "https://developers.google.com/workspace/gmail/api/auth/scopes",
    "verification_note": "Official Gmail API REST resources, guides and OAuth scopes are documented. This package implements an OAuth 2.0 single-mailbox send adapter; deployment authorization and live connectivity remain unverified.",
    "live_connection_verified": False,
}

class GoogleProductAPIManager:
    def get_api(self):
        return dict(API)

    def status(self):
        return {"success": True, **self.get_api(), "api_calls_performed": 0}

    def is_implementable(self):
        return API["api_status"] == "VERIFIED_OFFICIAL_API"

def get_manager():
    return GoogleProductAPIManager()

__all__ = ["GoogleProductAPIManager", "get_manager", "API"]
