"""Adobe OAuth identity API package metadata; no token exchange is performed."""
from __future__ import annotations

from typing import Any


class AdobeOAuthIdentityAPIManager:
    NAME = "ADOBE OAUTH IDENTITY API"
    PACKAGE_ID = "ADOBE-OAUTH-IDENTITY-API"

    def metadata(self) -> dict[str, Any]:
        return {
            "vendor": "Adobe",
            "package_id": self.PACKAGE_ID,
            "source_url": "https://developer.adobe.com/developer-console/docs/guides/",
            "implementation_status": "CATALOG_ONLY",
            "live_connection_verified": False,
        }


def get_manager() -> AdobeOAuthIdentityAPIManager:
    return AdobeOAuthIdentityAPIManager()


__all__ = ["AdobeOAuthIdentityAPIManager", "get_manager"]
