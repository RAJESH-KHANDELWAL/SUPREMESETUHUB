"""Compatibility import path for the canonical nested Google API Ecosystem."""
from pathlib import Path

__path__ = [str(
    Path(__file__).resolve().parent.parent
    / "google"
    / "google_api_services"
    / "google_api_ecosystem"
)]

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
