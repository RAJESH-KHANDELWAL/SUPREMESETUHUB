"""Global Android Infrastructure ecosystem package."""
from .manager import GlobalAndroidEcosystemManager, get_manager

LAYER = "INFRASTRUCTURE"
ECOSYSTEM_ID = "global-android-ecosystem"

__all__ = ["LAYER", "ECOSYSTEM_ID", "GlobalAndroidEcosystemManager", "get_manager"]
