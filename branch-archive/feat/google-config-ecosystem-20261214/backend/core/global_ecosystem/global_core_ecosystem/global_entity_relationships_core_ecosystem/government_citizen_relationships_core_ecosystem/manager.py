"""CORE semantics for Government and citizen."""
from dataclasses import dataclass
PACKAGE="government_citizen_relationships_core_ecosystem"
DOMAIN="Government and citizen"
PREDICATES=frozenset({
    "citizen_of",
    "resident_registered_with",
    "public_official_for",
    "agency_of",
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
