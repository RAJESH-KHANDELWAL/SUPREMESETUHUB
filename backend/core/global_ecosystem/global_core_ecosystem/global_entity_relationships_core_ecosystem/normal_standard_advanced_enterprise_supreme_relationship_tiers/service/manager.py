"""In-memory reference service for normal standard advanced enterprise supreme relationship tiers; inject durable storage in production."""
class RelationshipService:
 def __init__(self): self._records={}
 def register(self,record):
  if record.relationship_id in self._records: raise ValueError("duplicate relationship_id")
  self._records[record.relationship_id]=record; return record
 def get(self,relationship_id): return self._records.get(relationship_id)
 def list_for_entity(self,entity_id): return tuple(r for r in self._records.values() if r.subject_id==entity_id or r.object_id==entity_id)
