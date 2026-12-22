"""GitHub Core product and domain discovery orchestration; no provider calls."""
from __future__ import annotations
from .catalog import get_github_core_catalog, list_github_families
from .domain_catalog import github_domain_summary, list_github_domain_inventory
from .policy import GitHubCorePolicy
from .product_catalog import github_offerings_summary, get_github_offering, list_github_offerings

class GitHubCoreOrchestrator:
    def catalog(self): return get_github_core_catalog()
    def list_families(self, enabled_only=False):
        items = list_github_families()
        if enabled_only: items = [x for x in items if x.get("enabled", True)]
        safe = [GitHubCorePolicy.safe_summary(x) for x in items]
        return {"success": True, "count": len(safe), "families": safe}
    def get_family(self, family):
        needle = str(family).strip().casefold()
        if not needle: return None
        return next((GitHubCorePolicy.safe_summary(x) for x in list_github_families()
                     if needle in {x["family"].casefold(), x["name"].casefold(), x["ecosystem_id"].casefold()}), None)
    def list_products(self, enabled_only=False):
        items = self.catalog()["children"]
        if enabled_only: items = [x for x in items if x.get("enabled", True)]
        safe = [GitHubCorePolicy.safe_summary(x) for x in items]
        return {"success": True, "count": len(safe), "products": safe}
    def get_product(self, ecosystem_id): return self.get_family(ecosystem_id)
    def health(self):
        catalog = self.catalog(); summary = github_domain_summary()
        count = len(catalog["children"])
        return {"success": True, "ecosystem_id": catalog["ecosystem_id"], "status": "CORE_CATALOG_AVAILABLE",
                "family_count": count, "product_family_count": count,
                "domain_count": summary["domain_count"], "runtime_offering_count": summary["offering_count"],
                "enabled_product_family_count": sum(bool(x.get("enabled", True)) for x in catalog["children"]),
                "families_with_existing_api_routes": sum(bool(x.get("family_api_routes_implemented")) for x in catalog["children"]),
                "live_connections_verified": 0, "live_connections_verified_by_core": 0,
                "api_calls_performed": 0, "api_calls_performed_by_core": 0,
                "warning": "Catalog/domain classification does not prove API endpoint coverage, authorization, entitlement or live GitHub connectivity."}
    def offerings(self): return github_offerings_summary()
    def get_offering(self, family): return get_github_offering(family)
    def domains(self): return github_domain_summary()
    def domain_inventory(self): return list_github_domain_inventory()
    def dependency_map(self):
        return {"success": True, "edges": [
            {"core_module": x["core_module"], "api_catalog_ref": x.get("api_catalog_ref"),
             "api_transport_ref": x.get("shared_api_transport_ref"),
             "relationship": "DELEGATES_TO_API_INTEGRATION_LAYER"} for x in list_github_offerings()]}
__all__ = ["GitHubCoreOrchestrator"]
