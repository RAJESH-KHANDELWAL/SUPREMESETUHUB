"""Side-effect-free manager for Global Hotspot Core Ecosystem."""
from __future__ import annotations

from .catalog import get_catalog
from .contracts import HotspotConfig, HotspotLifecycle, LifecycleState, HealthReport


class HotspotCoreEcosystemManager:
    """Validate intent and track lifecycle; never changes host networking."""

    def __init__(self) -> None:
        self.lifecycle = HotspotLifecycle()

    def catalog(self) -> dict:
        return get_catalog()

    def supports(self, capability: str) -> bool:
        return isinstance(capability, str) and bool(capability.strip()) and capability.strip() in get_catalog()["capabilities"]

    def validate_config(self, config: HotspotConfig) -> HotspotConfig:
        if not isinstance(config, HotspotConfig):
            raise TypeError("config must be a HotspotConfig")
        return config.validate()

    def transition(self, target: LifecycleState) -> LifecycleState:
        return self.lifecycle.transition(target)

    def health(self, checks: dict[str, bool] | None = None) -> HealthReport:
        normalized = dict(checks or {})
        healthy = self.lifecycle.state == LifecycleState.RUNNING and all(normalized.values())
        return HealthReport(healthy=healthy, state=self.lifecycle.state, checks=normalized)
