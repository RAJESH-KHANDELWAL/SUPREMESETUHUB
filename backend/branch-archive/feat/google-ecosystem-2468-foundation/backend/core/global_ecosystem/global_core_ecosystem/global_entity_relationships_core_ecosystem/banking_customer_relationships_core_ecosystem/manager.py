"""CORE semantics for Banking customer and institution."""
from dataclasses import dataclass
PACKAGE="banking_customer_relationships_core_ecosystem"
DOMAIN="Banking customer and institution"
PREDICATES=frozenset({
    "customer_of",
    "account_holder_at",
    "authorized_signatory_for",
    "joint_account_holder_with",
})
@dataclass(frozen=True)
class RelationshipSemantics:
    predicate:str
    symmetric:bool=False
    requires_evidence:bool=True
    temporal:bool=True
class RelationshipManager:
    package=PACKAGE
    domain=DOMAIN
    predicates=PREDICATES
    def describe(self,predicate:str)->RelationshipSemantics:
        normalized=str(predicate).strip().lower()
        if normalized not in self.predicates: raise ValueError(f"Predicate outside {self.domain}: {normalized}")
        return RelationshipSemantics(normalized)
