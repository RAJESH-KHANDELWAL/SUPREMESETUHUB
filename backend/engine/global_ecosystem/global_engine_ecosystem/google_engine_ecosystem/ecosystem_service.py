"""Read-only catalog service."""
class EcosystemService:
    def __init__(self, registry): self.registry = registry
    def status(self): return {"layer":"ENGINE","records":len(self.registry.list_entries()),"mode":"offline","live_access":False}
