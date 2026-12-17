"""GitHub GitHub Copilot Cloud Sandboxes CORE manager; delegates to its metadata service."""
from .service import get_service
class GitHubProductManager:
    def __init__(self): self._service = get_service()
    def metadata(self): return self._service.metadata()
    def status(self): return self._service.status()
def get_manager(): return GitHubProductManager()
