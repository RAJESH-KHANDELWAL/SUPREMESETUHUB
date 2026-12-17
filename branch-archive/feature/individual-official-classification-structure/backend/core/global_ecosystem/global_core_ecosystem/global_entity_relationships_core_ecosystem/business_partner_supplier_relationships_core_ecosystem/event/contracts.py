"""Domain event envelope contracts; publishing is not enabled by this module."""
from dataclasses import dataclass, field
from typing import Any

@dataclass(frozen=True)
class RelationshipDomainEvent:
    event_id: str
    event_type: str
    relationship_id: str
    occurred_at: str
    payload: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        for name in ("event_id", "event_type", "relationship_id", "occurred_at"):
            if not getattr(self, name).strip():
                raise ValueError(f"{name} is required")
