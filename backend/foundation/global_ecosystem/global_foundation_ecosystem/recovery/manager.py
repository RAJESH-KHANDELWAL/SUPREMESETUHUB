"""Entry point for the RECOVERY foundation ecosystem."""
from .global_ecosystem.global_recovery_ecosystem.manager import get_manager as get_global_manager


class RecoveryFoundationEcosystemManager:
    NAME = "RECOVERY FOUNDATION ECOSYSTEM"
    VERSION = "1.0.0"

    def health(self):
        result = get_global_manager().health()
        return {**result, "foundation_ecosystem": self.NAME}


def get_manager():
    return RecoveryFoundationEcosystemManager()
