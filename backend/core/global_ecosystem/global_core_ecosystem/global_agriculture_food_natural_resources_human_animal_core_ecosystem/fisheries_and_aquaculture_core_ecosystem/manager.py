"""Read-only manager for Fisheries and Aquaculture."""
from .catalog import get_catalog, list_subdomains
class DomainManager:
    def status(self): return {"domain_id": "fisheries_and_aquaculture", "layer": "GLOBAL_CORE", "status": "REGISTERED_METADATA", "api_calls_enabled": False}
    def catalog(self): return get_catalog()
    def list_subdomains(self): return list_subdomains()
    def get_subdomain(self, subdomain_id):
        key = str(subdomain_id).strip().casefold().replace("-", "_")
        return next((x for x in list_subdomains() if x["subdomain_id"] == key), None)
def get_manager(): return DomainManager()
