"""Character metadata for fictional adult characters."""
from dataclasses import dataclass, field
from uuid import UUID, uuid4

@dataclass(frozen=True)
class Character:
    name: str
    age: int
    personality: str = ""
    biography: str = ""
    locale: str = "en"
    character_id: UUID = field(default_factory=uuid4)

    def __post_init__(self):
        if not self.name.strip() or self.age < 18:
            raise ValueError("A name and adult age are required")
