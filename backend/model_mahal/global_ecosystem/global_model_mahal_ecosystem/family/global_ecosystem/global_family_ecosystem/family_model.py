"""Family metadata for non-explicit fictional family drama."""
from dataclasses import dataclass, field
from uuid import UUID, uuid4


@dataclass(frozen=True)
class Family:
    name: str
    family_id: UUID = field(default_factory=uuid4)
    member_ids: tuple[UUID, ...] = ()

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Family name is required")
        if len(set(self.member_ids)) != len(self.member_ids):
            raise ValueError("Duplicate family members")
