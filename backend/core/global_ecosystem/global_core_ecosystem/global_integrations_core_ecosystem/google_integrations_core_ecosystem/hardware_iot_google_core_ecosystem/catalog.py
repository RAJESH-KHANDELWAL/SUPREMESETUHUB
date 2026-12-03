"""Google Hardware & IoT CORE catalog; metadata only."""

CATALOG = {
    "provider_id": "google",
    "provider_name": "Google",
    "domain_id": "HARDWARE_IOT",
    "domain_name": "Hardware & IoT",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "live_connection_verified": false,
    "api_calls_performed": 0,
    "services": [
        {
            "id": "GOOGLE_HARDWARE_IOT_1",
            "name": "Google Home APIs",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_HARDWARE_IOT_2",
            "name": "Android Things legacy references",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_HARDWARE_IOT_3",
            "name": "Nest Device Access",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        }
    ]
}


def get_catalog():
    return CATALOG
