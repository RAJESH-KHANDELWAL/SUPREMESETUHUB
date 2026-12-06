"""Read-only manager for the Global Engine Ecosystem foundation."""

from __future__ import annotations

from .provider_hierarchy import ENGINE_LAYERS, PROVIDER_REGISTRY, get_provider_hierarchy


class EngineManager:
    """Expose validated engine taxonomy without implying live execution."""

    def get_status(self) -> dict[str, object]:
        return {
            "ecosystem_id": "GLOBAL-ENGINE-ECOSYSTEM",
            "status": "FOUNDATION_ONLY",
            "layers": list(ENGINE_LAYERS),
            "provider_count": len(PROVIDER_REGISTRY),
            "live_connections_verified": False,
            "execution_enabled": False,
        }

    def get_provider_hierarchy(self) -> dict[str, object]:
        return get_provider_hierarchy()

    def validate_provider_registry(self) -> dict[str, object]:
        errors: list[str] = []
        seen: set[str] = set()
        for index, provider in enumerate(PROVIDER_REGISTRY):
            provider_id = provider.get("provider_id", "").strip()
            if not provider_id:
                errors.append(f"provider[{index}] is missing provider_id")
            elif provider_id in seen:
                errors.append(f"duplicate provider_id: {provider_id}")
            seen.add(provider_id)
            if not provider.get("name", "").strip():
                errors.append(f"provider[{index}] is missing name")
            if provider.get("status") not in {"VERIFIED_CATALOG_ONLY", "VERIFIED_ADAPTER"}:
                errors.append(f"provider[{index}] has unsupported status")
        return {"valid": not errors, "errors": errors, "provider_count": len(PROVIDER_REGISTRY)}
