"""Global Android Infrastructure ecosystem package."""
from .manager import GlobalAndroidEcosystemManager, get_manager

LAYER = "INFRASTRUCTURE"
ECOSYSTEM_ID = "global-android-ecosystem"
STATUS = "STRUCTURE_SCAFFOLD_ONLY"

__all__ = ["LAYER", "ECOSYSTEM_ID", "STATUS", "GlobalAndroidEcosystemManager", "get_manager"]
