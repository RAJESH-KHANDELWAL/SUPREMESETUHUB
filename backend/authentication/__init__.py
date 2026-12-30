"""Unified authentication package: accounts, login, sessions and credentials."""
from .manager import AuthenticationManager
from .models import Credential
from .global_ecosystem.global_authentication_ecosystem.user_management.global_ecosystem.global_user_management_ecosystem import (
    User,
    UserController,
    UserService,
)
from .auth_model import AuthenticationInfo
from .auth_service import AuthenticationService
from .auth_controller import AuthenticationController
from .auth_manager import AuthenticationManager as LoginAuthenticationManager

__all__ = [
    "AuthenticationManager", "LoginAuthenticationManager", "Credential",
    "User", "UserService", "UserController", "AuthenticationInfo",
    "AuthenticationService", "AuthenticationController",
]
