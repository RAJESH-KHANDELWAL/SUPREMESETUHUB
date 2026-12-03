"""Google Google Advertising CORE catalog; metadata only."""

CATALOG = {
    "provider_id": "google",
    "provider_name": "Google",
    "domain_id": "ADVERTISING",
    "domain_name": "Google Advertising",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "live_connection_verified": False,
    "api_calls_performed": 0,
    "services": [
        {
            "id": "GOOGLE_ADVERTISING_1",
            "name": "Google Ads API",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_ADVERTISING_2",
            "name": "Display & Video 360",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_ADVERTISING_3",
            "name": "Campaign Manager 360",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_ADVERTISING_4",
            "name": "Search Ads 360",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        }
    ]
}


def get_catalog():
    return CATALOG
