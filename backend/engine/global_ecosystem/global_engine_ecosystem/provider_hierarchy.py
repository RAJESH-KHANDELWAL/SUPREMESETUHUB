"""Canonical, data-only hierarchy for engine providers."""

ENGINE_LAYERS = (
    "orchestration", "workflow", "task_execution", "job_scheduling",
    "event_processing", "runtime", "build_and_deployment", "data_processing",
    "integration", "observability", "security_and_policy", "reliability_and_recovery",
)

# Intentionally empty until each provider is independently verified.
PROVIDER_REGISTRY: tuple[dict[str, str], ...] = ()


def get_provider_hierarchy() -> dict[str, object]:
    """Return a defensive snapshot; this is metadata, not a live engine."""
    return {
        "layers": list(ENGINE_LAYERS),
        "providers": [dict(provider) for provider in PROVIDER_REGISTRY],
        "provider_count": len(PROVIDER_REGISTRY),
        "live_connections_verified": False,
        "execution_enabled": False,
    }
