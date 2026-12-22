"""Metadata-only manager for Copernicus Data Space / Sentinel Hub APIs."""
from .service import CopernicusSentinelHubApiManagerService
class CopernicusSentinelHubApiManager:
    def __init__(self): self._service = CopernicusSentinelHubApiManagerService()
    def metadata(self): return self._service.metadata()
    def status(self):
        item = self.metadata()
        return {"provider": item["slug"], "name": item["name"], "api_family_count": len(item["families"]), "live_connection_verified": False, "requests_enabled": False}
def get_manager(): return CopernicusSentinelHubApiManager()
