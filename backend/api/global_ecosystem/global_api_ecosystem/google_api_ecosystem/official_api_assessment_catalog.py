"""Assessment view backed by Google's official API Discovery Directory.

This module intentionally performs no network request. Callers may supply a
Discovery Directory JSON payload; without one, the assessment remains pending.
"""
from __future__ import annotations

from typing import Any

from .official_catalog.manager import (
    DISCOVERY_DIRECTORY_URL,
    DISCOVERY_DOCUMENTATION_URL,
    normalize_discovery_directory,
)


def get_api_assessment(
    discovery_document: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Return assessed API versions from a caller-supplied official payload.

    An absent payload is not interpreted as an empty official directory.
    """
    if discovery_document is None:
        products: list[dict[str, Any]] = []
        status = "NOT_ASSESSED"
    else:
        products = normalize_discovery_directory(discovery_document)
        status = "OFFICIAL_DIRECTORY_PAYLOAD_PROVIDED"

    return {
        "provider": "Google",
        "source_url": DISCOVERY_DIRECTORY_URL,
        "documentation_url": DISCOVERY_DOCUMENTATION_URL,
        "api_status": status,
        "products": products,
        "count": len(products),
        "network_fetch_performed": False,
        "live_connection_verified": False,
    }


__all__ = ["get_api_assessment"]
