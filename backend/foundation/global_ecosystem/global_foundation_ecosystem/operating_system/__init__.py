"""OS Foundation exports, including the platform-neutral OS ecosystem."""
from .manager import IOSFoundationManager, OSFoundationManager
from .global_ecosystem.global_os_ecosystem import GlobalOSEcosystemManager

__all__ = ["IOSFoundationManager", "OSFoundationManager", "GlobalOSEcosystemManager"]
