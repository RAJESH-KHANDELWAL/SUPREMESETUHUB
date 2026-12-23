"""Public Python entry point for Rajesh Khandelwal Official identity."""
from .rajesh_khandelwal_official import (
    IDENTITY, DISPLAY_NAME, USERNAME, INSTAGRAM_USERNAME, DOMAIN_NAME, TAGLINE,
    GEOGRAPHIC_SCOPE, CONNECTED_KEYWORDS, URL_DIRECTORY, SOCIAL_PROFILES, get_identity,
)
__all__ = [
    "IDENTITY", "DISPLAY_NAME", "USERNAME", "INSTAGRAM_USERNAME", "DOMAIN_NAME",
    "TAGLINE", "GEOGRAPHIC_SCOPE", "CONNECTED_KEYWORDS", "URL_DIRECTORY",
    "SOCIAL_PROFILES", "get_identity",
]


# Shared owner profile gallery (same four selected photos across all profiles).
PROFILE_IMAGES = [
    {
        "media_id": 6616,
        "url": "https://drrajeshkhandelwalibc.com/wp-content/uploads/2026/07/DR-RAJESH-KHANDELWAL-IBC-K1-1.jpg",
        "role": "primary"
    },
    {
        "media_id": 3119,
        "url": "https://rajeshkhandelwalofficial.com/wp-content/uploads/2026/05/DR-RAJESH-KHANDELWAL-IBC-K1.jpg",
        "role": "additional"
    },
    {
        "media_id": 3014,
        "url": "https://rajeshkhandelwalofficial.com/wp-content/uploads/2026/04/DR-RAJESH-KHANDELWAL-IBC-K1-1.jpg",
        "role": "additional"
    },
    {
        "media_id": 1882,
        "url": "https://drrajeshkhandelwalibc.com/wp-content/uploads/2026/03/DR-RAJESH-KHANDELWAL-IBC-K1-3.jpg",
        "role": "additional"
    }
]
if isinstance(IDENTITY, dict):
    IDENTITY["profile_images"] = PROFILE_IMAGES
