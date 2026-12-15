"""CORE semantics for Sibling and family ties relationships."""
from __future__ import annotations
from dataclasses import dataclass

PACKAGE = "sibling_family_relationships_core_ecosystem"
DOMAIN = "Sibling and family ties"
PREDICATES = frozenset({
    "sibling_of",
    "half_sibling_of",
    "step_sibling_of",
    "foster_sibling_of",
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
