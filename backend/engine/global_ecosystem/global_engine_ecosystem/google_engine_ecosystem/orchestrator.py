"""Offline engine ecosystem orchestration facade."""
class EngineOrchestrator:
    def __init__(self, service): self.service = service
    def inspect(self): return self.service.status()
