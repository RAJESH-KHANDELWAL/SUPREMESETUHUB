"""CORE semantics for Intellectual property licensing."""
from dataclasses import dataclass
PACKAGE="intellectual_property_license_relationships_core_ecosystem"
DOMAIN="Intellectual property licensing"
PREDICATES=frozenset({
    "owns_ip_rights_in",
    "licenses_ip_to",
    "licensee_of",
    "authorized_distributor_for",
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
