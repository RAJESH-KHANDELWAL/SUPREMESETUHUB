"""Google Firebase & App Development CORE catalog; metadata only."""

CATALOG = {
    "provider_id": "google",
    "provider_name": "Google",
    "domain_id": "FIREBASE_APP_DEVELOPMENT",
    "domain_name": "Firebase & App Development",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "live_connection_verified": False,
    "api_calls_performed": 0,
    "services": [
        {
            "id": "GOOGLE_FIREBASE_APP_DEVELOPMENT_1",
            "name": "Firebase Authentication",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_FIREBASE_APP_DEVELOPMENT_2",
            "name": "Firestore",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_FIREBASE_APP_DEVELOPMENT_3",
            "name": "Realtime Database",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_FIREBASE_APP_DEVELOPMENT_4",
            "name": "Cloud Messaging",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_FIREBASE_APP_DEVELOPMENT_5",
            "name": "Remote Config",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_FIREBASE_APP_DEVELOPMENT_6",
            "name": "App Check",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_FIREBASE_APP_DEVELOPMENT_7",
            "name": "Crashlytics",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        }
    ]
}


def get_catalog():
    return CATALOG
