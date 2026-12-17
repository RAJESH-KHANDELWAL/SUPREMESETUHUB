"""GitHub Actions CORE manager; delegates to its family service."""
from .service import GitHubActionsCoreService
class GitHubActionsCoreManager:
    def __init__(self): self._service = GitHubActionsCoreService()
    def metadata(self): return self._service.status()
    def status(self): return self._service.status()
    def capabilities(self): return self._service.capabilities()
    def authorize_capability(self, capability, context=None): return self._service.authorize_capability(capability, context)
def get_manager(): return GitHubActionsCoreManager()
