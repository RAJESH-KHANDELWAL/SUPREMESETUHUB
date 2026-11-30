"""Atlassian provider API ecosystem metadata and family listing."""
from __future__ import annotations

PROVIDER_API_ECOSYSTEM = {
    "provider_id": "atlassian",
    "name": "ATLASSIAN API ECOSYSTEM",
    "vendor": "Atlassian",
    "families": ["BUSINESS", "DEVELOPER", "TOOLS", "PLATFORM", "ADMINISTRATION", "OPERATIONS"],
    "products": [
        "Jira Cloud Platform and Jira Software Cloud",
        "Confluence Cloud",
        "Jira Service Management",
        "Bitbucket Cloud",
        "Cloud Administration and Identity",
        "Trello REST API",
        "Compass REST and GraphQL API",
        "Statuspage REST API",
        "Opsgenie REST API",
        "Assets / CMDB REST API",
        "Customer Service Management REST API",
        "Atlassian API Access REST API",
    ],
    "api_family_paths": [
        "atlassian_jira_api_ecosystem",
        "atlassian_confluence_api_ecosystem",
        "atlassian_jira_service_management_api_ecosystem",
        "atlassian_bitbucket_api_ecosystem",
        "atlassian_admin_identity_api_ecosystem",
        "atlassian_trello_api_ecosystem",
        "atlassian_compass_api_ecosystem",
        "atlassian_statuspage_api_ecosystem",
        "atlassian_opsgenie_api_ecosystem",
        "atlassian_assets_api_ecosystem",
        "atlassian_customer_service_management_api_ecosystem",
        "atlassian_api_access_api_ecosystem",
    ],
    "scope": (
        "Official Atlassian product REST APIs, GraphQL APIs and platform services. "
        "Each family has independent authentication, scopes, entitlements, "
        "tenant permissions, pagination and rate-limit boundaries."
    ),
    "status": "OFFICIAL_DOCUMENTATION_CATALOG",
    "live_connection_verified": False,
}

def list_atlassian_api_ecosystems():
    """Return declared API families, not a claim of live connectivity."""
    return list(PROVIDER_API_ECOSYSTEM["products"])

def get_atlassian_api_ecosystem():
    """Return a defensive copy of provider API metadata."""
    return {
        **PROVIDER_API_ECOSYSTEM,
        "products": list(PROVIDER_API_ECOSYSTEM["products"]),
        "api_family_paths": list(PROVIDER_API_ECOSYSTEM["api_family_paths"]),
        "families": list(PROVIDER_API_ECOSYSTEM["families"]),
    }
