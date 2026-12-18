"""CORE semantics for Franchise business relationships."""
from dataclasses import dataclass
PACKAGE="franchise_business_relationships_core_ecosystem"
DOMAIN="Franchise business relationships"
PREDICATES=frozenset({
    "franchisee_of",
    "franchises_to",
    "master_franchisee_of",
    "territory_operator_for",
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
