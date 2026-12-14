"""Google Search Console API metadata and implementation status."""
from __future__ import annotations

API = {
    "provider": "google",
    "product_id": "google_search_console",
    "product_name": "Google Search Console",
    "api_folder": "google_search_console_api_ecosystem",
    "official_api_name": "Search Console API",
    "api_status": "VERIFIED_OFFICIAL_API",
    "implementation_status": "READ_ONLY_REST_ADAPTER_IMPLEMENTED",
    "official_documentation_url": "https://developers.google.com/webmaster-tools/v1/api_reference_index",
    "required_oauth_scope": "https://www.googleapis.com/auth/webmasters.readonly",
    "supported_operations": [
        "list_sites",
        "get_site",
        "query_search_analytics",
        "list_sitemaps",
        "get_sitemap",
        "inspect_url",
    ],
    "verification_note": (
        "Official REST endpoints and OAuth scope are documented; adapter coverage is "
        "limited to the listed read operations. API enablement, user permissions, "
        "OAuth consent and live connectivity remain deployment prerequisites."
    ),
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
