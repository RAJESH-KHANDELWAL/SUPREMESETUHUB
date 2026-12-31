"""College starting point for fictional young adult characters."""
from dataclasses import dataclass

@dataclass(frozen=True)
class CollegeProfile:
    character_id: str
    age: int
    institution: str
    subject: str

    def __post_init__(self) -> None:
        if type(self.age) is not int or self.age < 20:
            raise ValueError("Main college characters must be at least 20")
        if not all(v.strip() for v in (self.character_id, self.institution, self.subject)):
            raise ValueError("Character, institution and subject required")
