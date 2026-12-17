"""CORE semantics for Education student and teacher."""
from dataclasses import dataclass
PACKAGE="education_student_teacher_relationships_core_ecosystem"
DOMAIN="Education student and teacher"
PREDICATES=frozenset({
    "student_of",
    "teaches",
    "enrolled_at",
    "mentored_by",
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
