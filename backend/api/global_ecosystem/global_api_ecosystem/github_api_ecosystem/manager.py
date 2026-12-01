"""Canonical manager for the GitHub API Ecosystem; catalogue metadata only."""
from .github_api_ecosystem import GITHUB_API_ECOSYSTEM
from .official_api_catalog import (
    list_official_api_surfaces, get_official_api_surface,
    list_rest_resource_groups, get_rest_resource_group,
)

class GitHubApiEcosystemManager:
    def status(self):
        return {
            "provider": "github",
            "ecosystem": "GITHUB API ECOSYSTEM",
            "family_count": len(list_official_api_surfaces()),
            "rest_resource_group_count": len(list_rest_resource_groups()),
            "live_connection_verified": False,
            "requests_enabled": False,
        }

    def list_families(self):
        return list_official_api_surfaces()

    def get_family(self, slug):
        return get_official_api_surface(slug)

    def list_rest_resources(self):
        return list_rest_resource_groups()

    def get_rest_resource(self, slug):
        return get_rest_resource_group(slug)

    def provider_metadata(self):
        return dict(GITHUB_API_ECOSYSTEM)

def get_manager():
    return GitHubApiEcosystemManager()

__all__ = ["GitHubApiEcosystemManager", "get_manager"]
