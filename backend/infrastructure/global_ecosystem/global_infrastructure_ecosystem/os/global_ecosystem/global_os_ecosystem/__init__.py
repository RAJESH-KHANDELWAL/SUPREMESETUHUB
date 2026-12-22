"""Global OS Infrastructure ecosystem package."""
from .manager import GlobalOSEcosystemManager, get_manager

LAYER = "INFRASTRUCTURE"
ECOSYSTEM_ID = "global-os-ecosystem"

__all__ = ["LAYER", "ECOSYSTEM_ID", "GlobalOSEcosystemManager", "get_manager"]
