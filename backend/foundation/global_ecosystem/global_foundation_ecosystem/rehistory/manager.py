"""Entry point for the REHISTORY foundation ecosystem."""
from .global_ecosystem.global_rehistory_ecosystem.manager import get_manager as get_global_manager


class RehistoryFoundationEcosystemManager:
    NAME = "REHISTORY FOUNDATION ECOSYSTEM"
    VERSION = "1.0.0"

    def health(self):
        result = get_global_manager().health()
        return {**result, "foundation_ecosystem": self.NAME}


def get_manager():
    return RehistoryFoundationEcosystemManager()
