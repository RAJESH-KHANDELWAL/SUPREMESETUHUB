"""GitHub authentication CORE family manager; delegates to its service layer."""
from .service import GitHubAuthenticationCoreService
class GitHubAuthenticationCoreManager:
    def __init__(self): self._service = GitHubAuthenticationCoreService()
    def metadata(self): return self._service.status()
    def status(self): return self._service.status()
    def capabilities(self): return self._service.capabilities()
    def authorize_capability(self, capability, context=None): return self._service.authorize_capability(capability, context)
def get_manager(): return GitHubAuthenticationCoreManager()
