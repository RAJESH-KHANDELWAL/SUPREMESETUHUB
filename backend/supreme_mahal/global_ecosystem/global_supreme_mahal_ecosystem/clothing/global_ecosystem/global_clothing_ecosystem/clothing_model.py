"""Voluntary clothing preferences, with no mandated cultural identity."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ClothingPreference:
    character_id: str
    original_styles: tuple[str, ...]
    adopted_styles: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.character_id.strip() or not self.original_styles:
            raise ValueError("Character and at least one original style required")
        if any(not style.strip() for style in (*self.original_styles, *self.adopted_styles)):
            raise ValueError("Clothing style must not be blank")
