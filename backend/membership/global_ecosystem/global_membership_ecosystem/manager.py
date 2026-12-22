"""Global membership ecosystem manager facade."""
from backend.membership.controller import MembershipController
class GlobalMembershipEcosystemManager(MembershipController):
    """Canonical membership controller facade."""
__all__ = ["GlobalMembershipEcosystemManager"]
