"""Entry point for the SYNC foundation ecosystem."""
from .global_ecosystem.global_sync_ecosystem.manager import get_manager as get_global_manager


class SyncFoundationEcosystemManager:
    NAME = "SYNC FOUNDATION ECOSYSTEM"
    VERSION = "1.0.0"

    def health(self):
        result = get_global_manager().health()
        return {**result, "foundation_ecosystem": self.NAME}


def get_manager():
    return SyncFoundationEcosystemManager()
