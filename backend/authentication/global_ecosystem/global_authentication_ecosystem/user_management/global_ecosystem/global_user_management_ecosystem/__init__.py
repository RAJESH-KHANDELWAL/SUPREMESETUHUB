"""User account management integrated into the authentication domain."""
from .model import User
from .service import UserService
from .controller import UserController

__all__ = ["User", "UserService", "UserController"]
