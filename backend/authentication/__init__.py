"""Unified authentication package: accounts, login, sessions and credentials."""
from .global_ecosystem.global_authentication_ecosystem.manager import AuthenticationManager
from .global_ecosystem.global_authentication_ecosystem.models import Credential
from .global_ecosystem.global_authentication_ecosystem.user_management.global_ecosystem.global_user_management_ecosystem import (
    User,
    UserController,
    UserService,
)
from .global_ecosystem.global_authentication_ecosystem.auth_model import AuthenticationInfo
from .global_ecosystem.global_authentication_ecosystem.auth_service import AuthenticationService
from .global_ecosystem.global_authentication_ecosystem.auth_controller import AuthenticationController
from .global_ecosystem.global_authentication_ecosystem.auth_manager import AuthenticationManager as LoginAuthenticationManager

__all__ = [
    "AuthenticationManager", "LoginAuthenticationManager", "Credential",
    "User", "UserService", "UserController", "AuthenticationInfo",
    "AuthenticationService", "AuthenticationController",
]
