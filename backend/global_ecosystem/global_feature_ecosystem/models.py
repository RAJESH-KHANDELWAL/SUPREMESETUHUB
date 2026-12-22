"""Typed feature metadata."""
from dataclasses import dataclass


@dataclass(frozen=True)
class FeatureDefinition:
    key: str
    name: str
    enabled: bool = True

    def __post_init__(self) -> None:
        if not self.key or self.key.strip() != self.key:
            raise ValueError("Feature key must be a non-empty trimmed string")
        if not self.name or self.name.strip() != self.name:
            raise ValueError("Feature name must be a non-empty trimmed string")
        if not isinstance(self.enabled, bool):
            raise TypeError("Feature enabled must be a boolean")
