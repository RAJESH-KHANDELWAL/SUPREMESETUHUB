"""Provider-level manager for Google's SERVER ecosystem.

The product index is a repository-defined view. It does not claim that every
Google product is a server product or that any remote infrastructure is live.
"""
from __future__ import annotations
from pathlib import Path
from typing import Any
from .product_catalog import load_index, list_products as list_product_records
ROOT_PATH = Path(__file__).resolve().parent
EXPECTED_FAMILIES = tuple(sorted(p.name for p in ROOT_PATH.iterdir() if p.is_dir() and p.name.startswith("google_") and p.name.endswith("_server_ecosystem")))

class GoogleServerEcosystemManager:
    NAME = "GOOGLE SERVER ECOSYSTEM"
    PROVIDER = "Google"
    def list_families(self) -> dict[str, Any]:
        present = [{"folder":name,"path":str(ROOT_PATH/name),"exists":(ROOT_PATH/name).is_dir()} for name in EXPECTED_FAMILIES]
        return {"provider":self.PROVIDER,"ecosystem":self.NAME,"count":sum(item["exists"] for item in present),"expected_count":len(EXPECTED_FAMILIES),"families":present}
    def list_products(self) -> list[dict[str, Any]]:
        return list_product_records()
    def status(self) -> dict[str, Any]:
        inventory = self.list_families()
        index = load_index()
        products = index.get("product_ecosystems", [])
        verified_count = sum(
            1 for product in products
            if product.get("technical_mapping_status") == "VERIFIED"
        )
        return {"provider":self.PROVIDER,"layer":"SERVER","ecosystem":self.NAME,"root_path":str(ROOT_PATH),
            "status":"LOCAL_NAMESPACE_INDEX","product_server_ecosystem_count":inventory["count"],
            "family_count":inventory["count"],"expected_family_count":inventory["expected_count"],
            "product_index_count":index["layer_package_count"],
            "official_directory_match_count":index["official_directory_match_count"],
            "technical_mapping_verified_count":verified_count,"live_connection_verified":False,
            "cloud_resources_created":0,"deployments_performed":0}

def get_manager() -> GoogleServerEcosystemManager:
    return GoogleServerEcosystemManager()
__all__ = ["GoogleServerEcosystemManager","get_manager","EXPECTED_FAMILIES"]
