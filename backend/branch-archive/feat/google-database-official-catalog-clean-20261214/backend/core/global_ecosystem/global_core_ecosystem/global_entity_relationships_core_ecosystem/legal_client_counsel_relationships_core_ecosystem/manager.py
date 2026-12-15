"""CORE semantics for Legal client and counsel."""
from dataclasses import dataclass
PACKAGE="legal_client_counsel_relationships_core_ecosystem"
DOMAIN="Legal client and counsel"
PREDICATES=frozenset({
    "client_of",
    "represents",
    "counsels",
    "retained_by",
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
