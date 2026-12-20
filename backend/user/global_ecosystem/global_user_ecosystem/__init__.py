"""Global user ecosystem facade; implementation is owned by backend.authentication."""
from backend.authentication.user_management.model import User
from backend.authentication.user_management.service import UserService
__all__ = ["User", "UserService"]
