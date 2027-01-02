"""Provider-specific adapters for external integrations."""
from .adobe import AdobeProvider
from .bada_business import BadaBusinessProvider
from .google import GoogleProvider

__all__ = ["AdobeProvider", "BadaBusinessProvider", "GoogleProvider"]
