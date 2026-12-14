"""Global hardware ecosystem public interface."""
from .manager import GlobalHardwareEcosystemManager, get_manager
from .google_hardware_ecosystem import GoogleHardwareEcosystemManager

__all__ = [
    "GlobalHardwareEcosystemManager",
    "GoogleHardwareEcosystemManager",
    "get_manager",
]
