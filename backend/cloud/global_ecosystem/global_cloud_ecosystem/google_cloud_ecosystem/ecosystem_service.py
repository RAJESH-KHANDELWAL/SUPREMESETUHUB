"""Read-only Google Cloud catalog service."""
class CloudEcosystemService:
    def __init__(self, registry): self.registry = registry
    def status(self): return {"layer":"CLOUD","records":len(self.registry.list_entries()),"mode":"offline","live_provisioning":False}
