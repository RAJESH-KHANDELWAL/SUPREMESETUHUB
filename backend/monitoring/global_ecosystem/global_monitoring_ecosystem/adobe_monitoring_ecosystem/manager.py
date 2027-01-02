"""Summarize provider readiness and catalog coverage without returning credentials."""

from backend.integration.global_ecosystem.global_integration_ecosystem.adobe_integration_ecosystem.manager import get_provider
from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.manager import get_manager


def snapshot():
    health = get_provider().health()
    catalog = get_manager().status()
    return {
        "configuration": health["status"],
        "connection": health["connection"],
        "families": catalog["family_count"],
        "verified_connections": catalog["live_api_connections_verified"],
    }
