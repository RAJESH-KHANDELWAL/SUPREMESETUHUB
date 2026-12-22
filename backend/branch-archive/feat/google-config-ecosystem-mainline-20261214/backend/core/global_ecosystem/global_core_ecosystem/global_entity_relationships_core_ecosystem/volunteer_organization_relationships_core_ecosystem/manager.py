"""CORE semantics for Volunteer and organization."""
from dataclasses import dataclass
PACKAGE="volunteer_organization_relationships_core_ecosystem"
DOMAIN="Volunteer and organization"
PREDICATES=frozenset({
    "volunteers_for",
    "coordinates_volunteer",
    "member_of_volunteer_team",
    "supervises_volunteer",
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
