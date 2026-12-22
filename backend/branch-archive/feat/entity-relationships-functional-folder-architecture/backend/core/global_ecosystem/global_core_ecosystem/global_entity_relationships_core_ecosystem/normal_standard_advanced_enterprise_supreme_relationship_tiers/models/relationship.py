"""Canonical relationship model for normal standard advanced enterprise supreme relationship tiers."""
from dataclasses import dataclass, field
from typing import Any
@dataclass(frozen=True)
class RelationshipRecord:
 relationship_id:str
 subject_id:str
 predicate:str
 object_id:str
 status:str="UNVERIFIED"
 source_refs:tuple[str,...]=()
 metadata:dict[str,Any]=field(default_factory=dict)
 def __post_init__(self):
  if any(not getattr(self,k).strip() for k in ("relationship_id","subject_id","predicate","object_id")): raise ValueError("stable IDs and predicate are required")
  if self.status not in {"UNVERIFIED","ASSERTED","VERIFIED","REJECTED","REVOKED"}: raise ValueError("invalid status")
  if self.status=="VERIFIED" and not self.source_refs: raise ValueError("verified records require evidence")
