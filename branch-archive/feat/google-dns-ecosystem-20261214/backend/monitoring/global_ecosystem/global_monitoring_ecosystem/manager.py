"""Offline-first monitoring taxonomy and metadata validation."""
from __future__ import annotations
from typing import Any

MONITORING_CATEGORIES = (
    "metrics", "logs", "distributed_traces", "dashboards", "alerts",
    "health_checks", "service_level_objectives", "incident_events",
    "telemetry_pipeline", "synthetic_monitoring", "availability_monitoring",
    "performance_monitoring", "capacity_monitoring", "audit_events",
)

class GlobalMonitoringEcosystemManager:
    NAME = "GLOBAL MONITORING ECOSYSTEM"

    def categories(self) -> tuple[str, ...]:
        return MONITORING_CATEGORIES

    def validate_record(self, record: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(record, dict):
            raise TypeError("Monitoring record must be a dictionary.")
        category = record.get("category")
        if category not in MONITORING_CATEGORIES:
            raise ValueError("Unsupported monitoring category.")
        name = record.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Monitoring record requires a non-empty name.")
        return {
            "category": category, "name": name.strip(),
            "provider": record.get("provider"), "source_url": record.get("source_url"),
            "metadata_only": True, "telemetry_collection_verified": False,
        }

    def health(self) -> dict[str, Any]:
        return {
            "name": self.NAME, "healthy": True,
            "category_count": len(MONITORING_CATEGORIES),
            "checks": {"offline_taxonomy": True, "no_telemetry_collection": True, "no_alert_dispatch": True},
            "telemetry_collection_verified": False,
        }

def get_manager() -> GlobalMonitoringEcosystemManager:
    return GlobalMonitoringEcosystemManager()
