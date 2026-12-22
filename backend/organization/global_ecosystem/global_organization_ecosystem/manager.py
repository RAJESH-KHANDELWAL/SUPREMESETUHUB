"""Global organization ecosystem manager facade."""
from backend.organization.controller import OrganizationController
class GlobalOrganizationEcosystemManager(OrganizationController):
    """Canonical organization controller facade."""
__all__ = ["GlobalOrganizationEcosystemManager"]
