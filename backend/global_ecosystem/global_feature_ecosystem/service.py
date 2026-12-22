"""Application-facing feature lookup service."""
from .registry import FeatureRegistry


class FeatureService:
    def __init__(self, registry: FeatureRegistry) -> None:
        self._registry = registry

    def is_enabled(self, key: str) -> bool:
        feature = self._registry.get(key)
        return bool(feature and feature.enabled)

    def available_features(self) -> tuple[str, ...]:
        return tuple(
            feature.key
            for feature in self._registry.list_all()
            if feature.enabled
        )
