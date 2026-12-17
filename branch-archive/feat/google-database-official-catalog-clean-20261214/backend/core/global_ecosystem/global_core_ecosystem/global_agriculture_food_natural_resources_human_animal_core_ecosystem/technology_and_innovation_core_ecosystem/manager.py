"""Read-only manager for Technology and Innovation."""
from .catalog import get_catalog, list_subdomains
class DomainManager:
    def status(self): return {"domain_id": "technology_and_innovation", "layer": "GLOBAL_CORE", "status": "REGISTERED_METADATA", "api_calls_enabled": False}
    def catalog(self): return get_catalog()
    def list_subdomains(self): return list_subdomains()
    def get_subdomain(self, subdomain_id):
        key = str(subdomain_id).strip().casefold().replace("-", "_")
        return next((x for x in list_subdomains() if x["subdomain_id"] == key), None)
def get_manager(): return DomainManager()
