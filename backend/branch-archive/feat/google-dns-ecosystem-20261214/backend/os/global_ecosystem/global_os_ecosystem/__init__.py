"""Global operating-system ecosystem package."""
from .manager import get_ecosystem_name
from .google_os_ecosystem import GoogleOSEcosystemManager

__all__ = ["get_ecosystem_name", "GoogleOSEcosystemManager"]
