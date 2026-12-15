"""Runtime adapter from the API transport layer to the canonical CORE policy."""

from __future__ import annotations

from typing import Any


class CoreIntegrationUnavailable(RuntimeError):
    """Raised when the canonical CORE package cannot be loaded."""


def _core_manager():
    try:
        from backend.core.global_ecosystem.global_core_ecosystem.global_entity_relationships_core_ecosystem.manager import (
            get_manager,
        )
    except Exception as exc:
        raise CoreIntegrationUnavailable(
            "GLOBAL ENTITY RELATIONSHIPS CORE could not be imported"
        ) from exc
    return get_manager()


def integration_status() -> dict[str, Any]:
    """Report in-process CORE availability separately from CORE health."""
    manager = _core_manager()
    health = manager.health()
    return {
        "success": True,
        "integration": "API_TO_CORE_IN_PROCESS",
        "core_ecosystem_id": manager.ECOSYSTEM_ID,
        "core_healthy": bool(health.get("success")),
        "core_health": health,
        "external_provider_calls": 0,
        "relationship_claims_independently_verified": False,
    }


def validate_relationship(record: dict[str, Any]) -> dict[str, Any]:
    """Delegate relationship semantics to CORE; this operation never persists data."""
    return _core_manager().validate_relationship(record)


__all__ = [
    "CoreIntegrationUnavailable",
    "integration_status",
    "validate_relationship",
]
