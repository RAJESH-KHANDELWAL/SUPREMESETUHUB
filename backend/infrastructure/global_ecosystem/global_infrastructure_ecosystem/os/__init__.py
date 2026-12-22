"""Operating-system-neutral infrastructure domain."""
from .controller import OSController
from .model import OSResource
from .service import OSService

__all__ = ["OSController", "OSResource", "OSService"]
