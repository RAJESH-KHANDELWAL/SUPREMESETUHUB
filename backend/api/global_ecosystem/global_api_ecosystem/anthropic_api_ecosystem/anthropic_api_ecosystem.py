"""Anthropic provider-owned API ecosystem catalog.

The inventory separates documented REST APIs from beta APIs and capability
layers that are not standalone REST API families. Catalog metadata only.
"""
from __future__ import annotations

ANTHROPIC_API_ECOSYSTEM = {
    "provider_id": "anthropic",
    "name": "ANTHROPIC API ECOSYSTEM",
    "status": "CATALOG_ONLY",
    "live_connection_verified": False,
    "purpose": "Claude models, developer APIs and managed-agent platform APIs",
    "children": [
        {"id": "messages", "name": "Messages API", "folder": "anthropic_messages_api_ecosystem", "status": "DOCUMENTED"},
        {"id": "batches", "name": "Message Batches API", "folder": "anthropic_batches_api_ecosystem", "status": "DOCUMENTED"},
        {"id": "models", "name": "Models API", "folder": "anthropic_models_api_ecosystem", "status": "DOCUMENTED"},
        {"id": "token_counting", "name": "Token Counting API", "folder": "anthropic_token_counting_api_ecosystem", "status": "DOCUMENTED"},
        {"id": "files", "name": "Files API", "folder": "anthropic_files_api_ecosystem", "status": "DOCUMENTED"},
        {"id": "skills", "name": "Skills API", "folder": "anthropic_skills_api_ecosystem", "status": "PREVIEW"},
        {"id": "agents", "name": "Managed Agents API", "folder": "anthropic_agents_api_ecosystem", "status": "BETA"},
        {"id": "sessions", "name": "Managed Agent Sessions API", "folder": "anthropic_sessions_api_ecosystem", "status": "BETA"},
        {"id": "environments", "name": "Managed Agent Environments API", "folder": "anthropic_environments_api_ecosystem", "status": "BETA"},
        {"id": "admin_workspaces", "name": "Admin API and Workspaces", "folder": "anthropic_admin_workspaces_api_ecosystem", "status": "DOCUMENTED"},
        {"id": "managed_agents", "name": "Managed Agents API umbrella", "folder": "anthropic_managed_agents_api_ecosystem", "status": "UMBRELLA"},
        {"id": "tool_use", "name": "Tool Use capability", "folder": "anthropic_tool_use_api_ecosystem", "status": "CAPABILITY_NOT_STANDALONE_ENDPOINT"},
        {"id": "auth_identity", "name": "Authentication and Workload Identity", "folder": "anthropic_auth_identity_ecosystem", "status": "AUTHENTICATION_CAPABILITY_NOT_PRODUCT_API"},
    ],
}

def list_anthropic_api_ecosystems() -> list[dict[str, str]]:
    return [dict(item) for item in ANTHROPIC_API_ECOSYSTEM["children"]]

__all__ = ["ANTHROPIC_API_ECOSYSTEM", "list_anthropic_api_ecosystems"]
