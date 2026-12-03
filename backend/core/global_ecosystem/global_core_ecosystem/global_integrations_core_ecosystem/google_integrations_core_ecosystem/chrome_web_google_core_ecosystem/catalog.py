"""Google Chrome & Web Platform CORE catalog; metadata only."""

CATALOG = {
    "provider_id": "google",
    "provider_name": "Google",
    "domain_id": "CHROME_WEB",
    "domain_name": "Chrome & Web Platform",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "live_connection_verified": false,
    "api_calls_performed": 0,
    "services": [
        {
            "id": "GOOGLE_CHROME_WEB_1",
            "name": "Chrome Management API",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_CHROME_WEB_2",
            "name": "Chrome Web Store API",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_CHROME_WEB_3",
            "name": "Web Risk API",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_CHROME_WEB_4",
            "name": "Safe Browsing API",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        }
    ]
}


def get_catalog():
    return CATALOG
