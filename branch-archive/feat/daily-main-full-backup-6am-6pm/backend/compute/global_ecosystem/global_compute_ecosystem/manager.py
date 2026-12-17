"""Offline-first global compute taxonomy and metadata validation."""
from __future__ import annotations
from typing import Any

COMPUTE_CATEGORIES = (
    "virtual_machine", "bare_metal", "container", "container_orchestration",
    "serverless", "cpu", "gpu_accelerator", "high_performance_compute",
    "edge_compute", "distributed_compute", "compute_scheduler", "autoscaling",
    "runtime_environment", "capacity_management", "workload_execution",
)

class GlobalComputeEcosystemManager:
    NAME = "GLOBAL COMPUTE ECOSYSTEM"

    def categories(self) -> tuple[str, ...]:
        return COMPUTE_CATEGORIES

    def validate_record(self, record: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(record, dict):
            raise TypeError("Compute record must be a dictionary.")
        category = record.get("category")
        if category not in COMPUTE_CATEGORIES:
            raise ValueError("Unsupported compute category.")
        name = record.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Compute record requires a non-empty name.")
        return {
            "category": category, "name": name.strip(),
            "provider": record.get("provider"), "region": record.get("region"),
            "source_url": record.get("source_url"), "metadata_only": True,
            "live_resource_verified": False,
        }

    def health(self) -> dict[str, Any]:
        return {
            "name": self.NAME, "healthy": True,
            "category_count": len(COMPUTE_CATEGORIES),
            "checks": {"offline_taxonomy": True, "no_resource_provisioning": True, "no_workload_execution": True},
            "live_resource_verified": False,
        }

def get_manager() -> GlobalComputeEcosystemManager:
    return GlobalComputeEcosystemManager()
