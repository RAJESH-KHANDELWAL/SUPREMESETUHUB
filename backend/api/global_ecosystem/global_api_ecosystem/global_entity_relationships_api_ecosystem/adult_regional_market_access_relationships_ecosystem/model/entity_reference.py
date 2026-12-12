"""Stable entity identity reference used by relationship API contracts."""
from dataclasses import dataclass
@dataclass(frozen=True, slots=True)
class EntityReference:
    entity_id: str
    entity_type: str
    canonical_uri: str | None = None
    source_system: str | None = None
    def __post_init__(self):
        for name in ("entity_id", "entity_type"):
            value = getattr(self, name)
            if not isinstance(value, str) or not value.strip(): raise ValueError(f"{name} is required")
