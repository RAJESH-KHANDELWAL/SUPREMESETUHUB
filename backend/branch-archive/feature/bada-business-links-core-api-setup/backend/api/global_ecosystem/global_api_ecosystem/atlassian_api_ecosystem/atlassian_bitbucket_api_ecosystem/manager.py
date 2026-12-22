"""Bitbucket Cloud API-family catalog manager; no network requests are performed."""
from __future__ import annotations

API_FAMILY = {
    "provider": "atlassian",
    "family": "Bitbucket Cloud",
    "layer": "API",
    "official_documentation": "https://developer.atlassian.com/cloud/bitbucket/rest/",
    "documentation_status": "OFFICIAL_DOCUMENTATION_INDEXED",
    "live_connection_verified": False,
}

class AtlassianBitbucketAPIManager:
    def catalog(self):
        return dict(API_FAMILY)
    def status(self):
        return {"success": True, **self.catalog(), "api_calls_performed": 0}

def get_manager():
    return AtlassianBitbucketAPIManager()

__all__ = ["AtlassianBitbucketAPIManager", "get_manager", "API_FAMILY"]
