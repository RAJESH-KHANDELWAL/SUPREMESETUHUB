"""Canonical manager for the GitHub API Ecosystem; catalogue metadata only."""
from .github_api_ecosystem import GITHUB_API_ECOSYSTEM
from .official_api_catalog import list_official_api_surfaces, get_official_api_surface

class GitHubApiEcosystemManager:
    def status(self):
        return {
            "provider": "github",
            "ecosystem": "GITHUB API ECOSYSTEM",
            "family_count": len(list_official_api_surfaces()),
            "live_connection_verified": False,
            "requests_enabled": False,
        }

    def list_families(self):
        return list_official_api_surfaces()

    def get_family(self, slug):
        return get_official_api_surface(slug)

    def provider_metadata(self):
        return dict(GITHUB_API_ECOSYSTEM)

def get_manager():
    return GitHubApiEcosystemManager()

__all__ = ["GitHubApiEcosystemManager", "get_manager"]
