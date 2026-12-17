"""Product-level Google Calendar API contract metadata.

Official documentation is verified; this metadata does not assert live access.
"""
from __future__ import annotations

import json

API = json.loads("""{
  "provider": "google",
  "product_id": "calendar",
  "product_name": "Google Calendar",
  "api_folder": "google_calendar_api_ecosystem",
  "official_api_name": "Google Calendar API",
  "api_status": "VERIFIED_OFFICIAL_API",
  "official_documentation_url": "https://developers.google.com/workspace/calendar/api/v3/reference",
  "official_overview_url": "https://developers.google.com/workspace/calendar/api/guides/overview",
  "official_oauth_scopes_url": "https://developers.google.com/workspace/calendar/api/auth",
  "documented_resource_groups": [
    "Acl", "CalendarList", "Calendars", "Channels",
    "Colors", "Events", "Freebusy", "Settings"
  ],
  "verification_note": "Google's official API overview, reference and OAuth scope documentation were checked. This verifies the published API contract, not a deployment's authorization or live connectivity.",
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
        }

    def is_implementable(self):
        return API["api_status"] == "VERIFIED_OFFICIAL_API"


def get_manager():
    return GoogleProductAPIManager()


__all__ = ["GoogleProductAPIManager", "get_manager", "API"]
