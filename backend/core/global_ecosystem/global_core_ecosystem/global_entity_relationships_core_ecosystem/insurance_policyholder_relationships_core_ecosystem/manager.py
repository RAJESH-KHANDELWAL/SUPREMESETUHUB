"""CORE semantics for Insurance policyholder and insurer."""
from dataclasses import dataclass
PACKAGE="insurance_policyholder_relationships_core_ecosystem"
DOMAIN="Insurance policyholder and insurer"
PREDICATES=frozenset({
    "policyholder_of",
    "insures",
    "beneficiary_of",
    "claims_against",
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
