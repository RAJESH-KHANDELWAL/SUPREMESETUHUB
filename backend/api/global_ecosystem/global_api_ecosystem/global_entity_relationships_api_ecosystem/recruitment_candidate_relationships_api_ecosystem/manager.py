"""API contract for Recruitment and candidate relationships relationships."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Mapping

PACKAGE = "recruitment_candidate_relationships_api_ecosystem"
DOMAIN = "Recruitment and candidate relationships"
ALLOWED_PREDICATES = frozenset({
    "recruits",
    "candidate_of",
    "referred_candidate_to",
    "interviewed_by",
})

@dataclass(frozen=True)
class RelationshipRequest:
    subject_id: str
    predicate: str
    object_id: str
    source: str = "user_asserted"

class RelationshipManager:
    """Validate the shape and vocabulary of a recruitment and candidate relationships edge."""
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
