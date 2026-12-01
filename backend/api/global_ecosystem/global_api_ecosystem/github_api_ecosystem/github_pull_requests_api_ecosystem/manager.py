"""GitHub pull_requests API-family manager; delegates to its service layer."""
from .service import get_service
class GitHubPullRequestsApiManager:
    def __init__(self): self._service = get_service()
    def metadata(self): return self._service.metadata()
    def status(self): return self._service.status()
def get_manager(): return GitHubPullRequestsApiManager()
