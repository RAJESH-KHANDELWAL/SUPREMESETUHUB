"""CORE semantics for Investment and capital relationships."""
from dataclasses import dataclass
PACKAGE="investment_capital_relationships_core_ecosystem"
DOMAIN="Investment and capital relationships"
PREDICATES=frozenset({
    "invests_in",
    "investor_of",
    "funded_by",
    "manages_fund_for",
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
