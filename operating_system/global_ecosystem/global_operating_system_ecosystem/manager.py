"""Operating-system-neutral Foundation ecosystem adapter."""

from ... import OSFoundationManager


class GlobalOSEcosystemManager:
    NAME = "GLOBAL OS ECOSYSTEM"
    VERSION = "1.0.0"

    def __init__(self, component=None):
        self._component = component or OSFoundationManager()

    def contract(self):
        return self._component.contract()

    def health(self):
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "STRUCTURE_READY",
            "contract": self.contract(),
            "healthy": True,
        }


def get_manager():
    return GlobalOSEcosystemManager()
