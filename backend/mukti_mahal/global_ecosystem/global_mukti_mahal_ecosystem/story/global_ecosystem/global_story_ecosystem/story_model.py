"""Metadata for non-explicit fictional narratives and cultural education."""
from dataclasses import dataclass, field
from uuid import UUID, uuid4


@dataclass(frozen=True)
class Story:
    title: str
    locale: str = 'hi-IN'
    synopsis: str = ''
    story_id: UUID = field(default_factory=uuid4)

    def __post_init__(self) -> None:
        if not self.title.strip() or not self.locale.strip():
            raise ValueError('Title and locale are required')


@dataclass(frozen=True)
class Chapter:
    story_id: UUID
    number: int
    title: str
    summary: str = ''
    chapter_id: UUID = field(default_factory=uuid4)

    def __post_init__(self) -> None:
        if self.number < 1 or not self.title.strip():
            raise ValueError('Positive chapter number and title are required')
