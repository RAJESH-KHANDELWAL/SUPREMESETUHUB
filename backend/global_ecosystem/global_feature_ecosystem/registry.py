"""In-memory registry for backend feature definitions."""
from .models import FeatureDefinition


class FeatureRegistry:
    def __init__(self) -> None:
        self._features: dict[str, FeatureDefinition] = {}

    def register(self, feature: FeatureDefinition) -> FeatureDefinition:
        if feature.key in self._features:
            raise ValueError(f"Feature already registered: {feature.key}")
        self._features[feature.key] = feature
        return feature

    def get(self, key: str) -> FeatureDefinition | None:
        return self._features.get(key)

    def list_all(self) -> tuple[FeatureDefinition, ...]:
        return tuple(self._features[key] for key in sorted(self._features))
