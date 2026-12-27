"""DATABASE-owned Engine Global Ecosystem integration package."""
from .manager import DatabaseEngineGlobalEcosystemManager, get_manager

ECOSYSTEM_ID = "GLOBAL-DATABASE-ENGINE-ECOSYSTEM"
STATUS = "DATABASE_ENGINE_INTEGRATION_BOUNDARY"

__all__ = ["ECOSYSTEM_ID", "STATUS", "DatabaseEngineGlobalEcosystemManager", "get_manager"]
