"""Canonical Google -> Google API Services -> Google API Ecosystem entry point.

The established API catalog and child folders remain in the legacy package
for compatibility while consumers migrate to this namespace.
"""

from backend.api.global_ecosystem.global_api_ecosystem.google_api_ecosystem.google_api_ecosystem import (
    GOOGLE_API_ECOSYSTEM,
    list_google_api_ecosystems,
)

LAYER = "API"
PROVIDER_ID = "google"
ECOSYSTEM_ID = "GOOGLE-API-ECOSYSTEM"

__all__ = [
    "GOOGLE_API_ECOSYSTEM",
    "list_google_api_ecosystems",
    "LAYER",
    "PROVIDER_ID",
    "ECOSYSTEM_ID",
]
