"""Google Google Play & Android CORE catalog; metadata only."""

CATALOG = {
    "provider_id": "google",
    "provider_name": "Google",
    "domain_id": "PLAY_ANDROID",
    "domain_name": "Google Play & Android",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "live_connection_verified": False,
    "api_calls_performed": 0,
    "services": [
        {
            "id": "GOOGLE_PLAY_ANDROID_1",
            "name": "Google Play Developer API",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_PLAY_ANDROID_2",
            "name": "Android Management API",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_PLAY_ANDROID_3",
            "name": "Play Integrity API",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_PLAY_ANDROID_4",
            "name": "Android Publisher API",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        }
    ]
}


def get_catalog():
    return CATALOG
