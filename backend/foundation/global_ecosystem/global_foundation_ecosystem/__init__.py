"""Backend Global Foundation Ecosystem package."""
from .manager import GlobalFoundationEcosystemManager, get_manager
from .android.manager import AndroidFoundationManager
from .os.manager import IOSFoundationManager

__all__ = [
    "GlobalFoundationEcosystemManager",
    "AndroidFoundationManager",
    "IOSFoundationManager",
    "get_manager",
]
