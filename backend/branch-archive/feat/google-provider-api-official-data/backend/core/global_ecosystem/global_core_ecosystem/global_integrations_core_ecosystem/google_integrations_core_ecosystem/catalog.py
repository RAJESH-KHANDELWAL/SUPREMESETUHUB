"""Canonical Google provider product-family catalog for CORE; metadata only."""
GOOGLE_PROVIDER = {
    "provider_id": "google",
    "provider_name": "Google",
    "domain_id": "GOOGLE",
    "status": "CORE_CATALOG_ONLY",
    "live_connection_verified": False,
    "api_calls_performed": 0,
    "execution_enabled": False,
    "product_families": [
        {"id":"CLOUD_PLATFORM","name":"Google Cloud Platform","folder":"cloud_platform_google_core_ecosystem","services":["Compute Engine", "Cloud Storage", "BigQuery", "Cloud Run", "GKE", "Cloud Functions", "Cloud SQL", "Pub/Sub", "Vertex AI"],"verification_required":True},
        {"id":"WORKSPACE","name":"Google Workspace","folder":"workspace_google_core_ecosystem","services":["Gmail", "Calendar", "Drive", "Docs", "Sheets", "Slides", "Forms", "Meet", "Chat", "Admin SDK"],"verification_required":True},
        {"id":"MAPS_PLATFORM","name":"Google Maps Platform","folder":"maps_platform_google_core_ecosystem","services":["Maps", "Places", "Routes", "Geocoding", "Geolocation", "Address Validation", "Route Optimization"],"verification_required":True},
        {"id":"ADVERTISING","name":"Google Advertising","folder":"advertising_google_core_ecosystem","services":["Google Ads API", "Display & Video 360", "Campaign Manager 360", "Search Ads 360"],"verification_required":True},
        {"id":"ANALYTICS_MEASUREMENT","name":"Analytics & Measurement","folder":"analytics_measurement_google_core_ecosystem","services":["Google Analytics Data API", "Google Analytics Admin API", "Tag Manager API", "Search Console API"],"verification_required":True},
        {"id":"YOUTUBE_MEDIA","name":"YouTube & Media","folder":"youtube_media_google_core_ecosystem","services":["YouTube Data API", "YouTube Analytics API", "YouTube Reporting API", "YouTube Live Streaming API"],"verification_required":True},
        {"id":"PLAY_ANDROID","name":"Google Play & Android","folder":"play_android_google_core_ecosystem","services":["Google Play Developer API", "Android Management API", "Play Integrity API", "Android Publisher API"],"verification_required":True},
        {"id":"CHROME_WEB","name":"Chrome & Web Platform","folder":"chrome_web_google_core_ecosystem","services":["Chrome Management API", "Chrome Web Store API", "Web Risk API", "Safe Browsing API"],"verification_required":True},
        {"id":"SEARCH","name":"Google Search & Discovery","folder":"search_google_core_ecosystem","services":["Custom Search JSON API", "Search Console API", "Indexing API", "Programmable Search Engine"],"verification_required":True},
        {"id":"FIREBASE_APP_DEVELOPMENT","name":"Firebase & App Development","folder":"firebase_app_development_google_core_ecosystem","services":["Firebase Authentication", "Firestore", "Realtime Database", "Cloud Messaging", "Remote Config", "App Check", "Crashlytics"],"verification_required":True},
        {"id":"AI_GENERATIVE_AI","name":"AI & Generative AI","folder":"ai_generative_ai_google_core_ecosystem","services":["Gemini API", "Vertex AI", "Model Garden", "AI Platform services"],"verification_required":True},
        {"id":"IDENTITY_SECURITY","name":"Identity & Security","folder":"identity_security_google_core_ecosystem","services":["Google Identity Services", "OAuth 2.0", "OpenID Connect", "Cloud Identity", "reCAPTCHA", "Secret Manager"],"verification_required":True},
        {"id":"DEVELOPER_TOOLS","name":"Developer Tools","folder":"developer_tools_google_core_ecosystem","services":["Google APIs Discovery", "API Gateway", "Cloud Build", "Artifact Registry", "Cloud Deploy", "Service Usage"],"verification_required":True},
        {"id":"PAYMENTS_WALLET","name":"Payments & Wallet","folder":"payments_wallet_google_core_ecosystem","services":["Google Pay API", "Google Wallet API", "Play Billing"],"verification_required":True},
        {"id":"HARDWARE_IOT","name":"Hardware & IoT","folder":"hardware_iot_google_core_ecosystem","services":["Google Home APIs", "Android Things legacy references", "Nest Device Access"],"verification_required":True}
    ],
}

def get_google_catalog():
    return {
        **GOOGLE_PROVIDER,
        "product_families": [dict(item) for item in GOOGLE_PROVIDER["product_families"]],
    }
