"""Global permission ecosystem manager facade."""
from backend.permission.controller import PermissionController
class GlobalPermissionEcosystemManager(PermissionController):
    """Canonical permission controller facade."""
__all__ = ["GlobalPermissionEcosystemManager"]
