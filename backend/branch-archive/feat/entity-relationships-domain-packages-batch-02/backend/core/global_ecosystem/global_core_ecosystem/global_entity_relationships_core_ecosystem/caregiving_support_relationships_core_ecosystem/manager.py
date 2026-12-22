"""CORE semantics for Caregiving and support relationships."""
from __future__ import annotations
from dataclasses import dataclass

PACKAGE = "caregiving_support_relationships_core_ecosystem"
DOMAIN = "Caregiving and support"
PREDICATES = frozenset({
    "cares_for",
    "receives_care_from",
    "supports",
    "caregiving_authorized_by",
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
