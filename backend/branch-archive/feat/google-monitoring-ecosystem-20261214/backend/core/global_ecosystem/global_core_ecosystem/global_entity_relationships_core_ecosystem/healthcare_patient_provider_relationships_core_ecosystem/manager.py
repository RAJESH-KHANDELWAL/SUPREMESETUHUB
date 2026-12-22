"""CORE semantics for Healthcare patient and provider."""
from dataclasses import dataclass
PACKAGE="healthcare_patient_provider_relationships_core_ecosystem"
DOMAIN="Healthcare patient and provider"
PREDICATES=frozenset({
    "patient_of",
    "treats",
    "care_team_member_of",
    "referred_to",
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
