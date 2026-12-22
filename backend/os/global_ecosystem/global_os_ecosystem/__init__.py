"""Global operating-system ecosystem package."""
from .manager import GlobalOSEcosystemManager, get_ecosystem_name, get_manager
from .google_os_ecosystem import GoogleOSEcosystemManager
__all__ = ["GlobalOSEcosystemManager", "get_ecosystem_name", "get_manager", "GoogleOSEcosystemManager"]
