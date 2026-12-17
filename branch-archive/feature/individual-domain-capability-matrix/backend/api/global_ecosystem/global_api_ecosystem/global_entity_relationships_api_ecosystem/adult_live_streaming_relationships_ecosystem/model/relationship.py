"""Relationship identity model shared by category API packages."""
from dataclasses import dataclass
@dataclass(frozen=True, slots=True)
class RelationshipReference:
    relationship_id: str
    subject_id: str
    predicate: str
    object_id: str
    status: str = "PROPOSED"
    def __post_init__(self):
        for name in ("relationship_id", "subject_id", "predicate", "object_id", "status"):
            value = getattr(self, name)
            if not isinstance(value, str) or not value.strip(): raise ValueError(f"{name} is required")
