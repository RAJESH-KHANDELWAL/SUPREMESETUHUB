"""Character metadata for non-explicit fictional storytelling."""
from dataclasses import dataclass
from uuid import UUID, uuid4
from dataclasses import field


@dataclass(frozen=True)
class Character:
    name: str
    age: int
    personality: str = ''
    biography: str = ''
    locale: str = 'hi-IN'
    character_id: UUID = field(default_factory=uuid4)

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError('Character name is required')
        if self.age < 18:
            raise ValueError('Characters in this world must be adults')
        if not self.locale.strip():
            raise ValueError('Locale is required')
