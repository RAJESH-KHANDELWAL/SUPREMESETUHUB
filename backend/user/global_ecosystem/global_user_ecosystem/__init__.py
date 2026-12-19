"""Global user ecosystem facade; implementation remains canonical in backend.users."""
from backend.users.model import User
from backend.users.service import UserService
__all__ = ["User", "UserService"]
