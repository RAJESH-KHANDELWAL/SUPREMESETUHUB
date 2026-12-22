"""CORE repository adapter boundary for normal standard advanced enterprise supreme relationship tiers API."""
class RelationshipAPIService:
 def __init__(self,repository=None): self.repository=repository
 def get(self,relationship_id): return self.repository.get(relationship_id) if self.repository else None
 def list_for_entity(self,entity_id): return self.repository.list_for_entity(entity_id) if self.repository else ()
 def create(self,payload):
  if self.repository is None: raise RuntimeError("CORE repository adapter is not configured")
  raise NotImplementedError("Map validated input to canonical CORE RelationshipRecord before enabling writes")
