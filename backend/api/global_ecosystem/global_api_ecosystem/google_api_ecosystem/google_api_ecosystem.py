"""Google API ecosystem metadata and child catalog access."""
from __future__ import annotations

GOOGLE_API_ECOSYSTEM = {
    "provider_id": "google",
    "name": "GOOGLE API ECOSYSTEM",
    "status": "ADAPTER_SCAFFOLDS_AVAILABLE_NOT_LIVE_VERIFIED",
    "live_connection_verified": False,
    "platforms": [
        "Google Workspace", "Google Cloud", "Google Maps Platform",
        "Google Play", "Google Search Console", "Google Analytics", "Firebase",
        "Google Ads", "Google Business Profile", "YouTube",
    ],
    "api_families": [
        "gmail", "drive", "calendar", "sheets", "docs", "slides",
        "forms", "chat", "meet", "admin_sdk", "people", "youtube", "maps",
        "business_profile", "ads", "analytics", "search_console", "cloud",
        "firebase", "identity_oauth", "vertex_ai", "gemini",
    ],
    "api_service_groups": {
        "GOOGLE_WORKSPACE_APIS": ["gmail", "drive", "calendar", "sheets", "docs", "slides", "forms", "chat", "meet", "admin_sdk", "people"],
        "GOOGLE_CLOUD_AND_DEVELOPER_APIS": ["cloud", "firebase", "identity_oauth", "vertex_ai", "gemini"],
        "GOOGLE_MAPS_AND_LOCATION_APIS": ["maps"],
        "GOOGLE_BUSINESS_ADVERTISING_AND_MEASUREMENT_APIS": ["business_profile", "ads", "analytics"],
        "GOOGLE_SEARCH_AND_MEDIA_APIS": ["search_console", "youtube"],
    },
    "children": [
        {"id": "gmail", "name": "GOOGLE GMAIL API ECOSYSTEM", "folder": "google_gmail_api_ecosystem", "status": "product_adapter_scaffold_not_live_verified"},
        {"id": "drive", "name": "GOOGLE DRIVE API ECOSYSTEM", "folder": "google_drive_api_ecosystem", "status": "transport_adapter_scaffold_not_live_verified"},
        {"id": "calendar", "name": "GOOGLE CALENDAR API ECOSYSTEM", "folder": "google_calendar_api_ecosystem", "status": "transport_adapter_scaffold_not_live_verified"},
        {"id": "contacts", "name": "GOOGLE CONTACTS API COMPATIBILITY ALIAS", "folder": "google_contacts_api_ecosystem", "status": "COMPATIBILITY_ALIAS", "alias_of": "people"},
        {"id": "sheets", "name": "GOOGLE SHEETS API ECOSYSTEM", "folder": "google_sheets_api_ecosystem", "status": "transport_adapter_scaffold_not_live_verified"},
        {"id": "docs", "name": "GOOGLE DOCS API ECOSYSTEM", "folder": "google_docs_api_ecosystem", "status": "transport_adapter_scaffold_not_live_verified"},
        {"id": "slides", "name": "GOOGLE SLIDES API ECOSYSTEM", "folder": "google_slides_api_ecosystem", "status": "transport_adapter_scaffold_not_live_verified"},
        {"id": "forms", "name": "GOOGLE FORMS API ECOSYSTEM", "folder": "google_forms_api_ecosystem", "status": "transport_adapter_scaffold_not_live_verified"},
        {"id": "chat", "name": "GOOGLE CHAT API ECOSYSTEM", "folder": "google_chat_api_ecosystem", "status": "transport_adapter_scaffold_not_live_verified"},
        {"id": "meet", "name": "GOOGLE MEET API ECOSYSTEM", "folder": "google_meet_api_ecosystem", "status": "transport_adapter_scaffold_not_live_verified"},
        {"id": "admin_sdk", "name": "GOOGLE ADMIN SDK API ECOSYSTEM", "folder": "google_admin_sdk_api_ecosystem", "status": "transport_adapter_scaffold_not_live_verified"},
        {"id": "people", "name": "GOOGLE PEOPLE API ECOSYSTEM", "folder": "google_people_api_ecosystem", "status": "transport_adapter_scaffold_not_live_verified"},
        {"id": "youtube", "name": "GOOGLE YOUTUBE API ECOSYSTEM", "folder": "google_youtube_api_ecosystem", "status": "transport_adapter_scaffold_not_live_verified"},
        {"id": "maps", "name": "GOOGLE MAPS PLATFORM API ECOSYSTEM", "folder": "google_maps_platform_api_ecosystem", "status": "transport_adapter_scaffold_not_live_verified"},
        {"id": "business_profile", "name": "GOOGLE BUSINESS PROFILE API ECOSYSTEM", "folder": "google_business_profile_api_ecosystem", "status": "transport_adapter_scaffold_not_live_verified"},
        {"id": "ads", "name": "GOOGLE ADS API ECOSYSTEM", "folder": "google_ads_api_ecosystem", "status": "transport_adapter_scaffold_not_live_verified"},
        {"id": "analytics", "name": "GOOGLE ANALYTICS API ECOSYSTEM", "folder": "google_analytics_api_ecosystem", "status": "transport_adapter_scaffold_not_live_verified"},
        {"id": "search_console", "name": "GOOGLE SEARCH CONSOLE API ECOSYSTEM", "folder": "google_search_console_api_ecosystem", "status": "transport_adapter_scaffold_not_live_verified"},
        {"id": "cloud", "name": "GOOGLE CLOUD API ECOSYSTEM", "folder": "google_cloud_api_ecosystem", "status": "transport_adapter_scaffold_not_live_verified"},
        {"id": "firebase", "name": "GOOGLE FIREBASE API ECOSYSTEM", "folder": "google_firebase_api_ecosystem", "status": "transport_adapter_scaffold_not_live_verified"},
        {"id": "identity_oauth", "name": "GOOGLE IDENTITY AND OAUTH API ECOSYSTEM", "folder": "google_identity_oauth_api_ecosystem", "status": "transport_adapter_scaffold_not_live_verified"},
        {"id": "vertex_ai", "name": "GOOGLE VERTEX AI API ECOSYSTEM", "folder": "google_vertex_ai_api_ecosystem", "status": "transport_adapter_scaffold_not_live_verified"},
        {"id": "gemini", "name": "GOOGLE GEMINI API ECOSYSTEM", "folder": "google_gemini_api_ecosystem", "status": "adapter_scaffold"},
    ],
    "related_ecosystems": [
        "GLOBAL AI API ECOSYSTEM", "GLOBAL CLOUD API ECOSYSTEM",
        "GLOBAL COMMUNICATION API ECOSYSTEM", "GLOBAL STORAGE API ECOSYSTEM",
        "GLOBAL SECURITY API ECOSYSTEM", "GLOBAL DEVELOPER API ECOSYSTEM",
    ],
    "adapter_path": "backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/transport.py",
    "credential_source": "environment_or_managed_secret_store",
}


def list_google_api_groups() -> dict[str, object]:
    """Return Google -> APIs Google exposes -> existing API ecosystem packages."""
    groups = []
    children_by_id = {item["id"]: dict(item) for item in GOOGLE_API_ECOSYSTEM["children"]}
    for group_id, api_ids in GOOGLE_API_ECOSYSTEM["api_service_groups"].items():
        groups.append({
            "group_id": group_id,
            "name": group_id.replace("_", " ").title(),
            "apis": [children_by_id[api_id] for api_id in api_ids if api_id in children_by_id],
        })
    return {
        "provider": "Google",
        "provider_id": "google",
        "provider_api_work": "Google APIs, developer interfaces and integration services",
        "api_ecosystem": GOOGLE_API_ECOSYSTEM["name"],
        "api_path": "backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem",
        "group_count": len(groups),
        "groups": groups,
    }


def list_google_api_ecosystems() -> dict[str, object]:
    """List child Google API catalogs; this does not assert live connectivity."""
    children = [dict(item) for item in GOOGLE_API_ECOSYSTEM["children"]]
    canonical = [item for item in children if item.get("status") != "COMPATIBILITY_ALIAS"]
    return {
        "success": True,
        "provider": GOOGLE_API_ECOSYSTEM["name"],
        "status": GOOGLE_API_ECOSYSTEM["status"],
        "live_connection_verified": False,
        "count": len(canonical),
        "package_count": len(children),
        "compatibility_alias_count": len(children) - len(canonical),
        "service_groups": list_google_api_groups()["groups"],
        "ecosystems": children,
    }
