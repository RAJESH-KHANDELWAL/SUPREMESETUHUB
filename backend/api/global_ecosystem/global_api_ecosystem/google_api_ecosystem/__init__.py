"""Public interface for the Google API Ecosystem."""

from .google_api_ecosystem import (
    GOOGLE_API_ECOSYSTEM,
    list_google_api_ecosystems,
    list_google_api_groups,
)
from .manager import GoogleAPIEcosystemManager, get_manager

__all__ = [
    "GOOGLE_API_ECOSYSTEM",
    "list_google_api_ecosystems",
    "list_google_api_groups",
    "GoogleAPIEcosystemManager",
    "get_manager",
]
