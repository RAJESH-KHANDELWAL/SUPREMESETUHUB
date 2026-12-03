"""API contract for Ancestry and genealogy relationships."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Mapping

PACKAGE = "ancestry_genealogy_relationships_api_ecosystem"
DOMAIN = "Ancestry and genealogy"
ALLOWED_PREDICATES = frozenset({
    "ancestor_of",
    "descendant_of",
    "lineage_of",
    "genealogically_related_to",
})

@dataclass(frozen=True)
class RelationshipRequest:
    subject_id: str
    predicate: str
    object_id: str
    source: str = "user_asserted"

class RelationshipManager:
    """Validate the shape and vocabulary of a ancestry and genealogy edge."""
    package = PACKAGE
    domain = DOMAIN
    allowed_predicates = ALLOWED_PREDICATES

    def validate(self, value: Mapping[str, Any]) -> RelationshipRequest:
        subject = str(value.get("subject_id", "")).strip()
        predicate = str(value.get("predicate", "")).strip().lower()
        object_id = str(value.get("object_id", "")).strip()
        source = str(value.get("source", "user_asserted")).strip() or "user_asserted"
        if not subject or not object_id:
            raise ValueError("subject_id and object_id are required")
        if predicate not in self.allowed_predicates:
            raise ValueError(f"Predicate is outside the {self.domain} scope: {predicate}")
        if subject == object_id:
            raise ValueError("Self-relationship edges are not accepted")
        return RelationshipRequest(subject, predicate, object_id, source)
