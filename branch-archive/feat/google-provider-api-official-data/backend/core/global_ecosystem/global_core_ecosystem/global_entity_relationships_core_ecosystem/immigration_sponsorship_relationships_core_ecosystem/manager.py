"""CORE semantics for Immigration sponsor and applicant."""
from dataclasses import dataclass
PACKAGE="immigration_sponsorship_relationships_core_ecosystem"
DOMAIN="Immigration sponsor and applicant"
PREDICATES=frozenset({
    "sponsors_immigration_of",
    "applicant_for",
    "dependent_of_sponsor",
    "petitioned_by",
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
