"""Backend Global Foundation Ecosystem package."""
from .manager import GlobalFoundationEcosystemManager, get_manager
from .android.manager import AndroidFoundationManager
from .operating_system.manager import IOSFoundationManager, OSFoundationManager

__all__ = [
    "GlobalFoundationEcosystemManager",
    "AndroidFoundationManager",
    "OSFoundationManager",
    "IOSFoundationManager",
    "get_manager",
]
