"""Metadata-only manager for NASA POWER API."""
from .service import NasaPowerApiManagerService
class NasaPowerApiManager:
    def __init__(self): self._service = NasaPowerApiManagerService()
    def metadata(self): return self._service.metadata()
    def status(self):
        item = self.metadata()
        return {"provider": item["slug"], "name": item["name"], "api_family_count": len(item["families"]), "live_connection_verified": False, "requests_enabled": False}
def get_manager(): return NasaPowerApiManager()
