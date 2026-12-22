"""Google Google Cloud Platform CORE catalog; metadata only."""

CATALOG = {
    "provider_id": "google",
    "provider_name": "Google",
    "domain_id": "CLOUD_PLATFORM",
    "domain_name": "Google Cloud Platform",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "live_connection_verified": False,
    "api_calls_performed": 0,
    "services": [
        {
            "id": "GOOGLE_CLOUD_PLATFORM_1",
            "name": "Compute Engine",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_CLOUD_PLATFORM_2",
            "name": "Cloud Storage",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_CLOUD_PLATFORM_3",
            "name": "BigQuery",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_CLOUD_PLATFORM_4",
            "name": "Cloud Run",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_CLOUD_PLATFORM_5",
            "name": "GKE",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_CLOUD_PLATFORM_6",
            "name": "Cloud Functions",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_CLOUD_PLATFORM_7",
            "name": "Cloud SQL",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_CLOUD_PLATFORM_8",
            "name": "Pub/Sub",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_CLOUD_PLATFORM_9",
            "name": "Vertex AI",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        }
    ]
}


def get_catalog():
    return CATALOG
