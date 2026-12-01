"""Authentication Core family manager; metadata only."""
from ..catalog import list_github_families
FAMILY = "authentication"
class GitHubAuthenticationCoreManager:
    def metadata(self):
        return next((item.copy() for item in list_github_families() if item.get("family") == FAMILY), None)
    def status(self):
        item = self.metadata()
        return {"provider":"github","family":FAMILY,"registered":item is not None,"runtime_verified":False,"live_calls_enabled":False}
def get_manager():
    return GitHubAuthenticationCoreManager()
