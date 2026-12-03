"""Google Google Search & Discovery CORE catalog; metadata only."""

CATALOG = {
    "provider_id": "google",
    "provider_name": "Google",
    "domain_id": "SEARCH",
    "domain_name": "Google Search & Discovery",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "live_connection_verified": false,
    "api_calls_performed": 0,
    "services": [
        {
            "id": "GOOGLE_SEARCH_1",
            "name": "Custom Search JSON API",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_SEARCH_2",
            "name": "Search Console API",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_SEARCH_3",
            "name": "Indexing API",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_SEARCH_4",
            "name": "Programmable Search Engine",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        }
    ]
}


def get_catalog():
    return CATALOG
