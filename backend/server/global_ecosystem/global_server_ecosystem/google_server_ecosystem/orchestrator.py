"""Offline orchestration facade for Google server inventory."""
class ServerOrchestrator:
    def __init__(self, service): self.service = service
    def inspect(self): return self.service.status()
