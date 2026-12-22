"""GitHub issues CORE manager; delegates to its family service."""
from .service import GitHubIssuesCoreService
class GitHubIssuesCoreManager:
    def __init__(self): self._service = GitHubIssuesCoreService()
    def metadata(self): return self._service.status()
    def status(self): return self._service.status()
    def capabilities(self): return self._service.capabilities()
    def authorize_capability(self, capability, context=None): return self._service.authorize_capability(capability, context)
def get_manager(): return GitHubIssuesCoreManager()
