"""Global OS Infrastructure ecosystem package."""
from .manager import GlobalOSEcosystemManager, get_manager

LAYER = "INFRASTRUCTURE"
ECOSYSTEM_ID = "global-os-ecosystem"
STATUS = "STRUCTURE_SCAFFOLD_ONLY"

__all__ = ["LAYER", "ECOSYSTEM_ID", "STATUS", "GlobalOSEcosystemManager", "get_manager"]
