"""Canonical entity reference value object."""
from dataclasses import dataclass

@dataclass(frozen=True)
class EntityReference:
    entity_id: str
    entity_type: str
    canonical_uri: str | None = None

    def __post_init__(self) -> None:
        if not self.entity_id.strip() or not self.entity_type.strip():
            raise ValueError("entity_id and entity_type are required")
