"""Backend Engine Global Database Ecosystem package."""
from .manager import DatabaseEngineEcosystemManager, get_manager

ECOSYSTEM_ID = "global-database-ecosystem"
STATUS = "STRUCTURE_SCAFFOLD_ONLY"

__all__ = ["ECOSYSTEM_ID", "STATUS", "DatabaseEngineEcosystemManager", "get_manager"]
