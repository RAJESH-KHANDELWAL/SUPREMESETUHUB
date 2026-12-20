"""Unified authentication package: accounts, login, sessions and credentials."""
from .manager import AuthenticationManager
from .models import Credential
from .user_management.model import User
from .user_management.service import UserService
from .user_management.controller import UserController
from .auth_model import AuthenticationInfo
from .auth_service import AuthenticationService
from .auth_controller import AuthenticationController
from .auth_manager import AuthenticationManager as LoginAuthenticationManager

__all__ = [
    "AuthenticationManager", "LoginAuthenticationManager", "Credential",
    "User", "UserService", "UserController", "AuthenticationInfo",
    "AuthenticationService", "AuthenticationController",
]
