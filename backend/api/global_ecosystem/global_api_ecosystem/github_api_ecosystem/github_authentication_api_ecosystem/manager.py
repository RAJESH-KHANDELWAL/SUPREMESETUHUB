"""Authentication API-family catalogue manager; no API requests are sent."""
from ..official_api_catalog import get_official_api_surface
API_FAMILY = "authentication"
class GitHubAuthenticationApiManager:
    def metadata(self):
        return get_official_api_surface(API_FAMILY) or {"slug":API_FAMILY,"name":"GitHub Authentication API family","status":"DOCUMENTED_FAMILY_GROUP"}
    def status(self):
        return {"provider":"github","api_family":API_FAMILY,"catalogue_registered":True,"runtime_verified":False,"requests_enabled":False}
def get_manager():
    return GitHubAuthenticationApiManager()
