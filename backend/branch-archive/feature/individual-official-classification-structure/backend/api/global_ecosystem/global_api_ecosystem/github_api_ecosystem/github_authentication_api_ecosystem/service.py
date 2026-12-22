"""GitHub AUTHENTICATION API-family service."""
from ..official_api_catalog import get_official_api_surface

API_FAMILY = "authentication"

class GitHubApiFamilyService:
    """Read-only official API-family metadata; no HTTP requests are sent."""
    def metadata(self):
        item = get_official_api_surface(API_FAMILY)
        return item or {"provider": "github", "slug": API_FAMILY, "registered": False}

    def status(self):
        item = self.metadata()
        return {"provider": "github", "api_family": API_FAMILY,
                "catalogue_registered": item.get("slug") == API_FAMILY,
                "runtime_verified": False, "requests_enabled": False}

def get_service():
    return GitHubApiFamilyService()
