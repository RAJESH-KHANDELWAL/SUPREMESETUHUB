"""Parent manager for all Bada Business child ecosystems."""
from __future__ import annotations
from pathlib import Path
from typing import Any
from .catalog import BUSINESS_ECOSYSTEMS, get_catalog

ROOT=Path(__file__).resolve().parent

def get_manager() -> "GlobalBadaBusinessEcosystemManager":
    return GlobalBadaBusinessEcosystemManager()

class GlobalBadaBusinessEcosystemManager:
    def get_catalog(self) -> dict[str, Any]:
        return get_catalog()

    def list_ecosystems(self) -> list[dict[str, Any]]:
        results=[]
        for item in BUSINESS_ECOSYSTEMS:
            package=ROOT/item["package_name"]
            has_manager=(package/"manager.py").is_file()
            has_catalog=(package/"catalog.py").is_file()
            if has_manager and has_catalog:
                implementation_status="MANAGER_AND_CATALOG_PRESENT"
            elif has_manager:
                implementation_status="MANAGER_ONLY"
            elif has_catalog:
                implementation_status="CATALOG_ONLY"
            else:
                implementation_status="SCAFFOLD_ONLY"
            results.append({
                **item,
                "path":str(package),
                "package_exists":package.is_dir(),
                "manager_exists":has_manager,
                "catalog_exists":has_catalog,
                "implementation_status":implementation_status,
            })
        return results

    def get_ecosystem(self, ecosystem_id: str) -> dict[str, Any] | None:
        key=ecosystem_id.strip().casefold()
        return next(
            (item for item in self.list_ecosystems()
             if item["ecosystem_id"].casefold()==key
             or item["package_name"].casefold()==key
             or item["domain"].casefold()==key),
            None,
        ) if key else None

    def health(self) -> dict[str, Any]:
        records=self.list_ecosystems()
        missing=[item["package_name"] for item in records if not item["package_exists"]]
        implemented=sum(item["manager_exists"] and item["catalog_exists"] for item in records)
        return {
            "ecosystem_id":"GLOBAL_BADA_BUSINESS_CORE",
            "status":"READY" if not missing else "DEGRADED",
            "registered_child_ecosystems":len(records),
            "package_directories_present":len(records)-len(missing),
            "manager_and_catalog_present":implemented,
            "implementation_incomplete":len(records)-implemented,
            "missing_package_directories":missing,
            "live_provider_connections_claimed":False,
        }
