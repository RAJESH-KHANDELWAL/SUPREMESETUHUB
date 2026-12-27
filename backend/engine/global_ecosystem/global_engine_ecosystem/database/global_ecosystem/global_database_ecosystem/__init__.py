"""Backend Engine Global Database Ecosystem package."""
from .manager import DatabaseEngineEcosystemManager, get_manager

ECOSYSTEM_ID = "GLOBAL-ENGINE-DATABASE-ECOSYSTEM"
STATUS = "ORCHESTRATION_BOUNDARY"

__all__ = [
    "ECOSYSTEM_ID",
    "STATUS",
    "DatabaseEngineEcosystemManager",
    "get_manager",
]
