"""API validation for Banking customer and institution."""
from dataclasses import dataclass
from typing import Any, Mapping
PACKAGE="banking_customer_relationships_api_ecosystem"
DOMAIN="Banking customer and institution"
ALLOWED_PREDICATES=frozenset({
    "customer_of",
    "account_holder_at",
    "authorized_signatory_for",
    "joint_account_holder_with",
})
@dataclass(frozen=True)
class RelationshipRequest:
    subject_id:str
    predicate:str
    object_id:str
    source:str="user_asserted"
class RelationshipManager:
    package=PACKAGE
    domain=DOMAIN
    allowed_predicates=ALLOWED_PREDICATES
    def validate(self,value:Mapping[str,Any])->RelationshipRequest:
        subject=str(value.get("subject_id","")).strip()
        predicate=str(value.get("predicate","")).strip().lower()
        obj=str(value.get("object_id","")).strip()
        source=str(value.get("source","user_asserted")).strip() or "user_asserted"
        if not subject or not obj: raise ValueError("subject_id and object_id are required")
        if predicate not in self.allowed_predicates: raise ValueError(f"Unsupported {self.domain} predicate: {predicate}")
        if subject==obj: raise ValueError("Self-relationship edges are not accepted")
        return RelationshipRequest(subject,predicate,obj,source)
