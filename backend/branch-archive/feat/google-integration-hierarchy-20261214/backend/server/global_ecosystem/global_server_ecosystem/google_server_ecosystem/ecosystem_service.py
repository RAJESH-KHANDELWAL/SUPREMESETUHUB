"""Read-only server inventory service."""
class ServerEcosystemService:
    def __init__(self, registry): self.registry = registry
    def status(self): return {"layer":"SERVER","records":len(self.registry.list_entries()),"mode":"offline","live_deployment":False}
