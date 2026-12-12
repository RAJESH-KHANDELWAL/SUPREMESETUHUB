"""CORE semantics for Divorce and separation relationships."""
from __future__ import annotations
from dataclasses import dataclass

PACKAGE = "divorce_separation_relationships_core_ecosystem"
DOMAIN = "Divorce and separation"
PREDICATES = frozenset({
    "divorced_from",
    "legally_separated_from",
    "former_spouse_of",
    "co_parent_with",
})

@dataclass(frozen=True)
class RelationshipSemantics:
    predicate: str
    symmetric: bool = False
    requires_evidence: bool = True
    temporal: bool = True

class RelationshipManager:
    """Resolve domain predicates and conservative semantic defaults."""
    package = PACKAGE
    domain = DOMAIN
    predicates = PREDICATES

    def describe(self, predicate: str) -> RelationshipSemantics:
        normalized = str(predicate).strip().lower()
        if normalized not in self.predicates:
            raise ValueError(f"Predicate is outside the {self.domain} scope: {normalized}")
        symmetric = normalized in {"sibling_of", "friend_of", "close_friend_of", "neighbor_of", "co_resident_with"}
        return RelationshipSemantics(normalized, symmetric=symmetric)
