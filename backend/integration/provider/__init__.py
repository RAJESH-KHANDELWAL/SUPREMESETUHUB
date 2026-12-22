"""Provider-specific adapters for external integrations."""
from .bada_business import BadaBusinessProvider
from .google import GoogleProvider

__all__ = ["BadaBusinessProvider", "GoogleProvider"]
