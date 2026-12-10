# Provider-level manager for Google's ENGINE ecosystem.
# This indexes repository namespaces; it does not claim live Google connectivity
# or execute remote workloads.
from __future__ import annotations

from typing import Any

from .catalog import CHILD_ECOSYSTEMS, list_engines
from .product_catalog import load_index, list_products as list_product_records
from .registry import EngineRegistry


class GoogleEngineEcosystemManager:
    NAME = "GOOGLE ENGINE ECOSYSTEM"
    PROVIDER = "Google"
    ROOT_PATH = "backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem"

    def __init__(self) -> None:
        self.registry = EngineRegistry()
        self.catalog = list_engines()

    def register(self, key: str, value: Any) -> Any:
        return self.registry.register(key, value)

    def get(self, key: str) -> Any:
        return self.registry.get(key)

    def list_child_ecosystems(self) -> dict[str, Any]:
        return {
            "provider": self.PROVIDER,
            "count": len(CHILD_ECOSYSTEMS),
            "children": list(CHILD_ECOSYSTEMS),
        }

    def list_products(self) -> list[dict[str, Any]]:
        return list_product_records()

    def register_api_adapters(
        self,
        *,
        gmail_service: Any | None = None,
        drive_service: Any | None = None,
        drive_access_token_provider: Any | None = None,
        calendar_service: Any | None = None,
        calendar_access_token_provider: Any | None = None,
    ) -> dict[str, Any]:
        """Explicitly connect injected API services to product ENGINE handlers.

        OAuth setup and token acquisition remain owned by the API/host layer.
        """
        from .api_adapters import register_google_api_adapters

        return register_google_api_adapters(
            self.registry,
            gmail_service=gmail_service,
            drive_service=drive_service,
            drive_access_token_provider=drive_access_token_provider,
            calendar_service=calendar_service,
            calendar_access_token_provider=calendar_access_token_provider,
        )

    def prepare_official_catalog(
        self,
        products: list[dict[str, Any]],
        apis: list[dict[str, Any]],
    ) -> Any:
        from .official_catalog.manager import GoogleOfficialCatalogEngine

        return GoogleOfficialCatalogEngine().prepare_batch(products, apis)

    def status(self) -> dict[str, Any]:
        index = load_index()
        products = index["product_ecosystems"]
        mapping_status_counts = {
            status: sum(row["technical_mapping_status"] == status for row in products)
            for status in (
                "NOT_YET_VERIFIED",
                "OFFICIAL_TECHNICAL_EVIDENCE_FOUND",
                "REPOSITORY_CONTRACT_ONLY",
                "LIVE_INTEGRATION_VERIFIED",
                "NO_PUBLIC_API_DOCUMENTED",
                "PRODUCT_RETIRED_OR_MERGED",
            )
        }
        verified_count = (
            mapping_status_counts["OFFICIAL_TECHNICAL_EVIDENCE_FOUND"]
            + mapping_status_counts["LIVE_INTEGRATION_VERIFIED"]
        )
        pending_count = mapping_status_counts["NOT_YET_VERIFIED"]
        repository_contract_only_count = mapping_status_counts["REPOSITORY_CONTRACT_ONLY"]
        no_public_api_documented_count = mapping_status_counts["NO_PUBLIC_API_DOCUMENTED"]
        product_retired_or_merged_count = mapping_status_counts["PRODUCT_RETIRED_OR_MERGED"]
        live_count = sum(row["live_connection_verified"] for row in products)
        return {
            "provider": self.PROVIDER,
            "layer": "ENGINE",
            "ecosystem": self.NAME,
            "root_path": self.ROOT_PATH,
            "status": "LOCAL_METADATA_AND_DISPATCH_BOUNDARY",
            "engine_descriptor_count": len(self.catalog),
            "product_ecosystem_count": len(CHILD_ECOSYSTEMS),
            "child_ecosystem_count": len(CHILD_ECOSYSTEMS),
            "product_index_count": index["layer_package_count"],
            "canonical_core_product_count": index.get("canonical_core_product_count", 0),
            "supplemental_engine_namespace_count": index.get("supplemental_engine_namespace_count", 0),
            "official_directory_match_count": index["official_directory_match_count"],
            "technical_mapping_status_counts": mapping_status_counts,
            "technical_mapping_verified_count": verified_count,
            "technical_mapping_pending_count": pending_count,
            "repository_contract_only_count": repository_contract_only_count,
            "no_public_api_documented_count": no_public_api_documented_count,
            "product_retired_or_merged_count": product_retired_or_merged_count,
            "no_public_api_or_retired_count": no_public_api_documented_count + product_retired_or_merged_count,
            "technical_mapping_counts_reconcile": (
                verified_count + pending_count + repository_contract_only_count
                + no_public_api_documented_count + product_retired_or_merged_count
                == index["layer_package_count"]
            ),
            "live_connection_verified_count": live_count,
            "registered_runtime_item_count": self.registry.count(),
            "runtime_registry_available": True,
            "live_connection_verified": live_count > 0,
            "remote_workloads_executed": 0,
        }


EcosystemEngineManager = GoogleEngineEcosystemManager


def get_manager() -> GoogleEngineEcosystemManager:
    return GoogleEngineEcosystemManager()


__all__ = ["GoogleEngineEcosystemManager", "EcosystemEngineManager", "get_manager"]
