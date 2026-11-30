"""Public package interface for the Google People Core ecosystem."""
from .ecosystem_config import (
    API_NAME,
    AVAILABILITY,
    LIVE_CONNECTION_ENABLED,
    PRODUCT_ID,
    PRODUCT_NAME,
)
from .service import GooglePeopleCoreService

ECOSYSTEM_ID = "GOOGLE-PEOPLE-CORE-ECOSYSTEM"
ECOSYSTEM_NAME = "GOOGLE PEOPLE CORE ECOSYSTEM"
API_CATALOG_REF = (
    "backend/api/global_ecosystem/global_api_ecosystem/"
    "google_api_ecosystem/google_people_api_ecosystem"
)
IMPLEMENTATION_STATUS = "CORE_CATALOG_ONLY"
LIVE_CONNECTION_VERIFIED = False

__all__ = [
    "API_NAME", "AVAILABILITY", "LIVE_CONNECTION_ENABLED", "PRODUCT_ID",
    "PRODUCT_NAME", "ECOSYSTEM_ID", "ECOSYSTEM_NAME", "API_CATALOG_REF",
    "IMPLEMENTATION_STATUS", "LIVE_CONNECTION_VERIFIED", "GooglePeopleCoreService",
]
