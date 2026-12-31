"""Household data for fictional non-explicit family drama."""
from dataclasses import dataclass

@dataclass(frozen=True)
class JointHousehold:
    family_id: str
    palace_id: str
    member_ids: tuple[str, ...]
    son_id: str
    daughter_id: str

    def __post_init__(self) -> None:
        if not self.family_id.strip() or any(not m.strip() for m in self.member_ids):
            raise ValueError("Family and member IDs required")
        if self.palace_id not in {"mukti_mahal", "model_mahal", "supreme_mahal"}:
            raise ValueError("Unknown palace")
        if len(set(self.member_ids)) != len(self.member_ids):
            raise ValueError("Duplicate household member")
        if self.son_id == self.daughter_id or not {self.son_id, self.daughter_id}.issubset(self.member_ids):
            raise ValueError("A distinct son and daughter must belong to the household")
