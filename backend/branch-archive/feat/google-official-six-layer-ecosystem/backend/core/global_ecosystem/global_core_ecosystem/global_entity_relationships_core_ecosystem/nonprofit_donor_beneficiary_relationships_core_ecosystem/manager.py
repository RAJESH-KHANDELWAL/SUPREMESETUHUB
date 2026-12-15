"""CORE semantics for Nonprofit donor and beneficiary."""
from dataclasses import dataclass
PACKAGE="nonprofit_donor_beneficiary_relationships_core_ecosystem"
DOMAIN="Nonprofit donor and beneficiary"
PREDICATES=frozenset({
    "donates_to",
    "beneficiary_of",
    "sponsors_program_for",
    "grant_recipient_of",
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
