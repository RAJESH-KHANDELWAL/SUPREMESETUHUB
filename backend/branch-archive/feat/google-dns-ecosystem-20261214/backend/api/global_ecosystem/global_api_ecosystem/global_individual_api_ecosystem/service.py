"""Status facade for Global Individual API metadata."""
from .catalog import get_catalog
from .orchestrator import GlobalIndividualAPIOrchestrator

class GlobalIndividualAPIService:
    def __init__(self):
        self.orchestrator = GlobalIndividualAPIOrchestrator()

    def status(self):
        return {
            "ecosystem": get_catalog(),
            "health": self.orchestrator.health(),
        }
