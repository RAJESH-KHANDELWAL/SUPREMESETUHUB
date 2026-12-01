"""Atlassian provider API ecosystem metadata and family listing."""
from __future__ import annotations

PROVIDER_API_ECOSYSTEM = {
    "provider_id": "atlassian",
    "name": "ATLASSIAN API ECOSYSTEM",
    "vendor": "Atlassian",
    "families": ["BUSINESS", "DEVELOPER", "TOOLS", "PLATFORM", "ADMINISTRATION", "OPERATIONS", "AI_AGENT_PROTOCOLS", "MIGRATION", "DATA_CENTER"],
    "products": [
        "Jira Cloud Platform REST API",
        "Jira Software Cloud REST API",
        "Confluence Cloud REST API",
        "Jira Service Management REST API",
        "Bitbucket Cloud REST API",
        "Cloud Administration and Identity APIs",
        "Trello REST API",
        "Compass REST and GraphQL API",
        "Statuspage REST API",
        "Opsgenie REST API (legacy; support ends 2027-04-05)",
        "Assets / CMDB REST API",
        "Customer Service Management REST API",
        "Atlassian API Access REST API",
        "Forms REST API",
        "Atlassian Platform GraphQL API",
        "Atlassian Cloud Migration APIs",
        "Forge Platform APIs and Runtime",
        "Atlassian Rovo MCP Server",
        "Atlassian Rovo A2A Gateway",
        "Jira Service Management Operations REST API",
        "Crowd Data Center REST API",
        "Fisheye REST API",
        "Crucible REST API",
    ],
    "api_family_paths": [
        "atlassian_jira_api_ecosystem",
        "atlassian_jira_software_api_ecosystem",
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
        "atlassian_forms_api_ecosystem",
        "atlassian_graphql_api_ecosystem",
        "atlassian_migration_api_ecosystem",
        "atlassian_forge_platform_api_ecosystem",
        "atlassian_rovo_mcp_api_ecosystem",
        "atlassian_rovo_a2a_api_ecosystem",
        "atlassian_jira_service_management_ops_api_ecosystem",
        "atlassian_crowd_api_ecosystem",
        "atlassian_fisheye_api_ecosystem",
        "atlassian_crucible_api_ecosystem",
    ],
    "scope": (
        "Official Atlassian product REST APIs, GraphQL APIs, developer platform "
        "interfaces, migration APIs and agent protocols. Each family has independent "
        "authentication, scopes, entitlements, tenant permissions and lifecycle."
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
