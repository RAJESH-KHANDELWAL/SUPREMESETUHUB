"""Shared Adobe API transport package metadata."""
from __future__ import annotations

from typing import Any


class AdobeSharedAPIManager:
    NAME = "ADOBE SHARED API TRANSPORT"
    PACKAGE_ID = "ADOBE-SHARED-API"

    def metadata(self) -> dict[str, Any]:
        return {
            "vendor": "Adobe",
            "package_id": self.PACKAGE_ID,
            "transport": "HTTPS_JSON",
            "automatic_post_retries": False,
            "secret_logging": False,
            "live_connection_verified": False,
        }


def get_manager() -> AdobeSharedAPIManager:
    return AdobeSharedAPIManager()


__all__ = ["AdobeSharedAPIManager", "get_manager"]
