"""Compatibility facade; the canonical generator lives in backend.identity."""
from backend.identity.generator import IdentityGenerator
IdentificationGenerator = IdentityGenerator
__all__ = ["IdentificationGenerator", "IdentityGenerator"]
