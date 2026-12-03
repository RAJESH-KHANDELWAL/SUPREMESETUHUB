"""Google Analytics & Measurement CORE catalog; metadata only."""

CATALOG = {
    "provider_id": "google",
    "provider_name": "Google",
    "domain_id": "ANALYTICS_MEASUREMENT",
    "domain_name": "Analytics & Measurement",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "live_connection_verified": false,
    "api_calls_performed": 0,
    "services": [
        {
            "id": "GOOGLE_ANALYTICS_MEASUREMENT_1",
            "name": "Google Analytics Data API",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_ANALYTICS_MEASUREMENT_2",
            "name": "Google Analytics Admin API",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_ANALYTICS_MEASUREMENT_3",
            "name": "Tag Manager API",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_ANALYTICS_MEASUREMENT_4",
            "name": "Search Console API",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        }
    ]
}


def get_catalog():
    return CATALOG
