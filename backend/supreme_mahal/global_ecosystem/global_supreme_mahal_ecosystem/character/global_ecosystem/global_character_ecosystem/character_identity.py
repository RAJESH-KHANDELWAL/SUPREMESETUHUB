"""Name registry for fictional characters across the three palace namespaces."""
import unicodedata
from dataclasses import dataclass

@dataclass(frozen=True)
class CharacterIdentity:
    character_id: str
    name: str
    palace_id: str

def normalized_name(name: str) -> str:
    return " ".join(unicodedata.normalize("NFKC", name).casefold().split())

def validate_identities(characters: tuple[CharacterIdentity, ...]) -> None:
    ids, names = set(), set()
    for character in characters:
        name = normalized_name(character.name)
        if not name or not character.character_id.strip():
            raise ValueError("Character ID and name required")
        if character.palace_id not in {"mukti_mahal", "model_mahal", "supreme_mahal"}:
            raise ValueError("Unknown palace")
        if character.character_id in ids or name in names:
            raise ValueError("Duplicate character ID or name")
        ids.add(character.character_id)
        names.add(name)
