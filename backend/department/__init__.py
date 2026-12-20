"""Department domain public API."""
from .controller import DepartmentController
from .model import Department
from .service import DepartmentService
__all__ = ["Department", "DepartmentController", "DepartmentService"]
