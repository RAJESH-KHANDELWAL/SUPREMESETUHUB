"""Google Ads API manager metadata backed by current official documentation."""
from __future__ import annotations

import json

API = json.loads("""{
  "provider": "google",
  "product_id": "google_ads",
  "product_name": "Google Ads",
  "api_folder": "google_ads_api_ecosystem",
  "official_api_name": "Google Ads API",
  "api_status": "VERIFIED_OFFICIAL_API",
  "official_documentation_url": "https://developers.google.com/google-ads/api/rest/auth",
  "verification_note": "Official REST/OAuth contract documented. Adapter supports customer-scoped v26 REST calls with OAuth bearer authentication and optional manager login-customer-id. Developer tokens were sunset on 2026-09-09; project API access is associated with the OAuth credential project. No deployment credentials or live account request have been verified.",
  "live_connection_verified": false
}""")

class GoogleProductAPIManager:
    def get_api(self):
        return dict(API)

    def status(self):
        return {
            "success": True,
            **self.get_api(),
            "api_calls_performed": 0,
            "adapter_available": True,
            "live_connection_verified": False,
        }

    def is_implementable(self):
        return API["api_status"] == "VERIFIED_OFFICIAL_API"


def get_manager():
    return GoogleProductAPIManager()


__all__ = ["GoogleProductAPIManager", "get_manager", "API"]
