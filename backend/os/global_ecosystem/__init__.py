"""Global ecosystem namespace for backend operating systems."""
from .global_os_ecosystem import GlobalOSEcosystemManager, GoogleOSEcosystemManager, get_manager
__all__ = ["GlobalOSEcosystemManager", "GoogleOSEcosystemManager", "get_manager"]
