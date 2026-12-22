"""Entry point for the RESYNC foundation ecosystem."""
from .global_ecosystem.global_resync_ecosystem.manager import get_manager as get_global_manager


class ResyncFoundationEcosystemManager:
    NAME = "RESYNC FOUNDATION ECOSYSTEM"
    VERSION = "1.0.0"

    def health(self):
        result = get_global_manager().health()
        return {**result, "foundation_ecosystem": self.NAME}


def get_manager():
    return ResyncFoundationEcosystemManager()
