"""Global identity ecosystem facade; implementation remains canonical in backend.identity."""
from backend.identity.generator import IdentityGenerator
from backend.identity.model import MasterIdentity
from backend.identity.service import IdentityService
__all__ = ["IdentityGenerator", "MasterIdentity", "IdentityService"]
