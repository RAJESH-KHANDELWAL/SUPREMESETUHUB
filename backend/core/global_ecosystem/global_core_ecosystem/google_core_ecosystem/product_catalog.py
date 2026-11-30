"""Unified view of the Google product inventory and its Core-family routing.

The source of truth for product names and availability is the existing Google
runtime catalog. This module does not invent endpoints or API availability.
"""
from __future__ import annotations

from typing import Any
import json
from pathlib import Path

from backend.global_ecosystem.google_ecosystem.runtime.service import GoogleEcosystemService

def _load_exact_core_routes() -> dict[str, str]:
    """Resolve every offering to its actual package path from the canonical index."""
    try:
        data = json.loads(
            Path(__file__).with_name("product_ecosystem_index.json").read_text(encoding="utf-8")
        )
    except (OSError, json.JSONDecodeError):
        return {}
    routes = {}
    for item in data.get("product_ecosystems", []):
        product_id = item.get("product_id")
        core_path = item.get("core_path")
        if product_id and core_path:
            package_name = Path(core_path).name
            routes[product_id] = package_name.upper().replace("_", "-")
    return routes


EXACT = _load_exact_core_routes()

CATEGORY = {
    "COMMUNICATION": "GOOGLE-CHAT-CORE-ECOSYSTEM",
    "COLLABORATION": "GOOGLE-CHAT-CORE-ECOSYSTEM",
    "VIDEO_MEETINGS": "GOOGLE-MEET-CORE-ECOSYSTEM",
    "SCHEDULING": "GOOGLE-CALENDAR-CORE-ECOSYSTEM",
    "CONTACTS": "GOOGLE-CONTACTS-CORE-ECOSYSTEM",
    "STORAGE": "GOOGLE-DRIVE-CORE-ECOSYSTEM",
    "PRODUCTIVITY": "GOOGLE-DOCS-CORE-ECOSYSTEM",
    "FORMS_AND_SURVEYS": "GOOGLE-FORMS-CORE-ECOSYSTEM",
    "ADMINISTRATION": "GOOGLE-ADMIN-SDK-CORE-ECOSYSTEM",
    "EDUCATION": "GOOGLE-ADMIN-SDK-CORE-ECOSYSTEM",
    "CLOUD_INFRASTRUCTURE": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "CLOUD_STORAGE": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "DNS_AND_NETWORKING": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "COMPUTE": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "CONTAINERS": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "SERVERLESS_COMPUTE": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "MANAGED_DATABASES": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "MESSAGING_AND_EVENTS": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "OBSERVABILITY": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "CI_CD": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "NETWORKING": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "DATABASE": "GOOGLE-FIREBASE-CORE-ECOSYSTEM",
    "APP_DEVELOPMENT_AND_BACKEND": "GOOGLE-FIREBASE-CORE-ECOSYSTEM",
    "WEB_HOSTING": "GOOGLE-FIREBASE-CORE-ECOSYSTEM",
    "APP_TESTING_AND_DISTRIBUTION": "GOOGLE-FIREBASE-CORE-ECOSYSTEM",
    "MAPS_AND_LOCATION": "GOOGLE-MAPS-CORE-ECOSYSTEM",
    "MAPS_AND_GEOSPATIAL": "GOOGLE-MAPS-CORE-ECOSYSTEM",
    "MAPS_AND_IMAGERY": "GOOGLE-MAPS-CORE-ECOSYSTEM",
    "MAPS_AND_ROUTES": "GOOGLE-MAPS-CORE-ECOSYSTEM",
    "SEARCH": "GOOGLE-SEARCH-CONSOLE-CORE-ECOSYSTEM",
    "SEO_AND_SEARCH_PERFORMANCE": "GOOGLE-SEARCH-CONSOLE-CORE-ECOSYSTEM",
    "ANALYTICS": "GOOGLE-ANALYTICS-CORE-ECOSYSTEM",
    "ANALYTICS_AND_TAGGING": "GOOGLE-ANALYTICS-CORE-ECOSYSTEM",
    "VIDEO_ANALYTICS": "GOOGLE-ANALYTICS-CORE-ECOSYSTEM",
    "ADVERTISING": "GOOGLE-ADS-CORE-ECOSYSTEM",
    "PUBLISHER_MONETIZATION": "GOOGLE-ADS-CORE-ECOSYSTEM",
    "MOBILE_ADVERTISING": "GOOGLE-ADS-CORE-ECOSYSTEM",
    "COMMERCE_AND_PRODUCT_FEEDS": "GOOGLE-ADS-CORE-ECOSYSTEM",
    "LOCAL_BUSINESS_PRESENCE": "GOOGLE-BUSINESS-PROFILE-CORE-ECOSYSTEM",
    "GENERATIVE_AI": "GOOGLE-GEMINI-CORE-ECOSYSTEM",
    "GENERATIVE_AI_DEVELOPER_TOOLS": "GOOGLE-GEMINI-CORE-ECOSYSTEM",
    "GENERATIVE_AI_AND_ML": "GOOGLE-VERTEX-AI-CORE-ECOSYSTEM",
    "NOTEBOOKS_AND_ML": "GOOGLE-VERTEX-AI-CORE-ECOSYSTEM",
    "DATA_WAREHOUSE": "GOOGLE-VERTEX-AI-CORE-ECOSYSTEM",
    "ENTERPRISE_SEARCH_AND_RAG": "GOOGLE-VERTEX-AI-CORE-ECOSYSTEM",
    "CONVERSATIONAL_AI": "GOOGLE-VERTEX-AI-CORE-ECOSYSTEM",
    "LANGUAGE_AI": "GOOGLE-VERTEX-AI-CORE-ECOSYSTEM",
    "VIDEO_ANALYSIS": "GOOGLE-VERTEX-AI-CORE-ECOSYSTEM",
    "PERSONALIZATION": "GOOGLE-VERTEX-AI-CORE-ECOSYSTEM",
    "VIDEO_AND_CHANNEL": "GOOGLE-YOUTUBE-CORE-ECOSYSTEM",
    "MEDIA": "GOOGLE-DRIVE-CORE-ECOSYSTEM",
    "IDENTITY_AND_SIGN_IN": "GOOGLE-IDENTITY-OAUTH-CORE-ECOSYSTEM",
    "IDENTITY_AND_AUTHENTICATION": "GOOGLE-IDENTITY-OAUTH-CORE-ECOSYSTEM",
    "IDENTITY_AND_DEVICE_MANAGEMENT": "GOOGLE-IDENTITY-OAUTH-CORE-ECOSYSTEM",
    "SECURITY": "GOOGLE-IDENTITY-OAUTH-CORE-ECOSYSTEM",
    "SECURITY_AND_ABUSE_PREVENTION": "GOOGLE-IDENTITY-OAUTH-CORE-ECOSYSTEM",
    "MULTI_FACTOR_AUTHENTICATION": "GOOGLE-IDENTITY-OAUTH-CORE-ECOSYSTEM",
    "ANDROID_ENTERPRISE": "GOOGLE-ADMIN-SDK-CORE-ECOSYSTEM",
    "ANDROID_PLATFORM": "GOOGLE-ADMIN-SDK-CORE-ECOSYSTEM",
    "ANDROID_APP_SECURITY": "GOOGLE-IDENTITY-OAUTH-CORE-ECOSYSTEM",
    "COMPLIANCE_AND_E_DISCOVERY": "GOOGLE-ADMIN-SDK-CORE-ECOSYSTEM",
    "DEVICE_MANAGEMENT": "GOOGLE-ADMIN-SDK-CORE-ECOSYSTEM",
    "MIGRATION": "GOOGLE-ADMIN-SDK-CORE-ECOSYSTEM",
    "NO_CODE_APPLICATIONS": "GOOGLE-FIREBASE-CORE-ECOSYSTEM",
    "AUTOMATION_AND_DEVELOPER_TOOLS": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "PUBLISHING_AND_BLOGGING": "GOOGLE-DOCS-CORE-ECOSYSTEM",
    "BOOKS_AND_DISCOVERY": "GOOGLE-SEARCH-CONSOLE-CORE-ECOSYSTEM",
    "BOOKS_AND_MEDIA": "GOOGLE-DRIVE-CORE-ECOSYSTEM",
    "WEB_DEVELOPMENT": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "DEVELOPER_RESOURCES": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "APP_DISTRIBUTION": "GOOGLE-FIREBASE-CORE-ECOSYSTEM",
    "APP_DISTRIBUTION_AND_REPORTING": "GOOGLE-FIREBASE-CORE-ECOSYSTEM",
    "APP_QUALITY_AND_CRASH_REPORTING": "GOOGLE-FIREBASE-CORE-ECOSYSTEM",
    "APP_CONFIGURATION": "GOOGLE-FIREBASE-CORE-ECOSYSTEM",
    "APP_PERFORMANCE": "GOOGLE-FIREBASE-CORE-ECOSYSTEM",
    "PUSH_NOTIFICATIONS": "GOOGLE-FIREBASE-CORE-ECOSYSTEM",
    "APP_ABUSE_PREVENTION": "GOOGLE-FIREBASE-CORE-ECOSYSTEM",
    "IDENTITY_AND_ACCESS_MANAGEMENT": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "SECRETS_MANAGEMENT": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "KEY_MANAGEMENT": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "ARTIFACT_STORAGE": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "NETWORK_SECURITY": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "CONTENT_DELIVERY": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "DATA_PROCESSING": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "WORKFLOW_ORCHESTRATION": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "APPLICATION_HOSTING": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "LANGUAGE_AND_TRANSLATION": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "AUDIO_AND_SPEECH": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "IMAGE_ANALYSIS": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "DOCUMENT_PROCESSING": "GOOGLE-CLOUD-CORE-ECOSYSTEM",
    "BUSINESS_INTELLIGENCE": "GOOGLE-ANALYTICS-CORE-ECOSYSTEM",
    "DIGITAL_WALLET": "GOOGLE-IDENTITY-OAUTH-CORE-ECOSYSTEM",
    "PAYMENTS": "GOOGLE-IDENTITY-OAUTH-CORE-ECOSYSTEM",
    "WEBSITE_BUILDER": "GOOGLE-DOCS-CORE-ECOSYSTEM",
    "NOTES": "GOOGLE-DOCS-CORE-ECOSYSTEM",
    "TASK_MANAGEMENT": "GOOGLE-CALENDAR-CORE-ECOSYSTEM",
    "SUBSCRIPTION_AND_STORAGE_PLAN": "GOOGLE-DRIVE-CORE-ECOSYSTEM",
    "WORKSPACE_EXTENSIONS": "GOOGLE-ADMIN-SDK-CORE-ECOSYSTEM",
    "NEWS": "GOOGLE-SEARCH-CONSOLE-CORE-ECOSYSTEM",
    "COMMERCE_DISCOVERY": "GOOGLE-ADS-CORE-ECOSYSTEM",
    "TRAVEL_SEARCH": "GOOGLE-MAPS-CORE-ECOSYSTEM",
    "TRAVEL": "GOOGLE-MAPS-CORE-ECOSYSTEM",
    "ARTS_AND_CULTURE": "GOOGLE-SEARCH-CONSOLE-CORE-ECOSYSTEM",
    "AUDIO_AND_MEDIA": "GOOGLE-YOUTUBE-CORE-ECOSYSTEM",
    "GAMING": "GOOGLE-FIREBASE-CORE-ECOSYSTEM",
    "FAMILY_AND_DEVICE_CONTROLS": "GOOGLE-ADMIN-SDK-CORE-ECOSYSTEM",
}


def list_google_offerings() -> list[dict[str, Any]]:
    """Return the runtime Google product inventory with Core routing."""
    results = []
    for product in GoogleEcosystemService().catalog():
        item = dict(product)
        family = EXACT.get(product["id"]) or CATEGORY.get(product.get("category", ""))
        item["core_family_id"] = family
        item["core_mapping_status"] = (
            "MAPPED_TO_CORE_FAMILY" if family else "SPECIALIZED_FAMILY_REVIEW_REQUIRED"
        )
        item["api_declared"] = bool(product.get("api"))
        # Compatibility field: indicates an API integration is declared for this
        # offering, not that OAuth, endpoints or live connectivity have been verified.
        item["api_available"] = bool(
            item["api_declared"]
            and product.get("integration_mode") not in {"PRODUCT_INFORMATION_ONLY", "SDK_INTEGRATION"}
            and product.get("availability") != "DISCONTINUED"
        )
        item["api_availability_status"] = (
            "DECLARED_NOT_LIVE_VERIFIED" if item["api_available"]
            else "API_DISCOVERY_REVIEW_REQUIRED" if "REVIEW_REQUIRED" in str(product.get("availability", ""))
            else "PRODUCT_INFORMATION_ONLY" if product.get("integration_mode") == "PRODUCT_INFORMATION_ONLY"
            else "SDK_INTEGRATION_ONLY" if product.get("integration_mode") == "SDK_INTEGRATION"
            else "NOT_DECLARED"
        )
        results.append(item)
    return results


def google_offerings_summary() -> dict[str, Any]:
    offerings = list_google_offerings()
    mapped = [item for item in offerings if item["core_family_id"]]
    unmapped = [item for item in offerings if not item["core_family_id"]]
    return {
        "success": True,
        "offering_count": len(offerings),
        "mapped_count": len(mapped),
        "specialized_review_count": len(unmapped),
        "api_declared_count": sum(item["api_declared"] for item in offerings),
        "api_availability_unverified_count": len(offerings),
        "product_information_only_count": sum(item["integration_mode"] == "PRODUCT_INFORMATION_ONLY" for item in offerings),
        "offerings": offerings,
        "specialized_review": [
            {"id": item["id"], "name": item["name"], "category": item["category"]}
            for item in unmapped
        ],
        "note": "API declarations require official Discovery-directory and product-documentation verification; catalog metadata does not prove a live integration.",
    }
