"""Resecurity Global Ecosystem package."""
from .manager import ResecurityEcosystemManager, get_manager

ECOSYSTEM_ID = "global-resecurity-ecosystem"
STATUS = "STRUCTURE_SCAFFOLD_ONLY"
__all__ = ["ECOSYSTEM_ID", "STATUS", "ResecurityEcosystemManager", "get_manager"]
