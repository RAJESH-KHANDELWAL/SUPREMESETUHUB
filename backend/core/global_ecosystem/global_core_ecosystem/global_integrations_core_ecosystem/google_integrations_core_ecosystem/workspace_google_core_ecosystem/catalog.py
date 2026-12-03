"""Google Google Workspace CORE catalog; metadata only."""

CATALOG = {
    "provider_id": "google",
    "provider_name": "Google",
    "domain_id": "WORKSPACE",
    "domain_name": "Google Workspace",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "live_connection_verified": false,
    "api_calls_performed": 0,
    "services": [
        {
            "id": "GOOGLE_WORKSPACE_1",
            "name": "Gmail",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_WORKSPACE_2",
            "name": "Calendar",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_WORKSPACE_3",
            "name": "Drive",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_WORKSPACE_4",
            "name": "Docs",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_WORKSPACE_5",
            "name": "Sheets",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_WORKSPACE_6",
            "name": "Slides",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_WORKSPACE_7",
            "name": "Forms",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_WORKSPACE_8",
            "name": "Meet",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_WORKSPACE_9",
            "name": "Chat",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_WORKSPACE_10",
            "name": "Admin SDK",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        }
    ]
}


def get_catalog():
    return CATALOG
