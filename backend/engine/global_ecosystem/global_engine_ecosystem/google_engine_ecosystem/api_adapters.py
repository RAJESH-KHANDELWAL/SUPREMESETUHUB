"""Explicit ENGINE-to-API adapter wiring for supported Google products.

API services and token providers are injected by the host application. This
module never creates OAuth credentials, stores tokens, or claims live access.
"""
from __future__ import annotations

from typing import Any, Callable

from .google_drive_engine_ecosystem.engine import ProviderEngine as GoogleDriveEngine
from .google_gmail_engine_ecosystem.engine import ProviderEngine as GoogleGmailEngine


def build_gmail_engine(api_service: Any) -> GoogleGmailEngine:
    """Bind the currently implemented Gmail API send operation to ENGINE."""
    send_email = getattr(api_service, "send_email", None)
    if not callable(send_email):
        raise TypeError("GMAIL_API_SERVICE_MUST_EXPOSE_SEND_EMAIL")

    def dispatch(operation: str, payload: dict[str, Any]) -> Any:
        if operation != "send_email":
            raise ValueError("GMAIL_ENGINE_OPERATION_NOT_SUPPORTED")
        allowed = {"to", "subject", "body", "cc"}
        if set(payload) - allowed:
            raise ValueError("GMAIL_SEND_PAYLOAD_CONTAINS_UNSUPPORTED_FIELDS")
        return send_email(
            to=payload.get("to"),
            subject=payload.get("subject"),
            body=payload.get("body"),
            cc=payload.get("cc"),
        )

    return GoogleGmailEngine(dispatch)


def build_drive_engine(
    api_service: Any,
    access_token_provider: Callable[[], str],
) -> GoogleDriveEngine:
    """Bind Drive REST requests while keeping token acquisition outside ENGINE."""
    request = getattr(api_service, "request", None)
    if not callable(request):
        raise TypeError("DRIVE_API_SERVICE_MUST_EXPOSE_REQUEST")
    if not callable(access_token_provider):
        raise TypeError("DRIVE_ACCESS_TOKEN_PROVIDER_MUST_BE_CALLABLE")

    def dispatch(operation: str, payload: dict[str, Any]) -> Any:
        if operation != "request":
            raise ValueError("DRIVE_ENGINE_OPERATION_NOT_SUPPORTED")
        allowed = {"method", "path", "query", "body"}
        if set(payload) - allowed:
            raise ValueError("DRIVE_REQUEST_PAYLOAD_CONTAINS_UNSUPPORTED_FIELDS")
        method = payload.get("method")
        path = payload.get("path")
        if not isinstance(method, str) or not isinstance(path, str):
            raise ValueError("DRIVE_REQUEST_METHOD_AND_PATH_REQUIRED")
        token = access_token_provider()
        if not isinstance(token, str) or not token.strip():
            raise RuntimeError("DRIVE_ACCESS_TOKEN_PROVIDER_RETURNED_NO_TOKEN")
        return request(
            method,
            path,
            access_token=token,
            query=payload.get("query"),
            body=payload.get("body"),
        )

    return GoogleDriveEngine(dispatch)


def register_google_api_adapters(
    registry: Any,
    *,
    gmail_service: Any | None = None,
    drive_service: Any | None = None,
    drive_access_token_provider: Callable[[], str] | None = None,
) -> dict[str, Any]:
    """Register only explicitly supplied API services in an ENGINE registry."""
    register_many = getattr(registry, "register_many", None)
    if not callable(register_many):
        raise TypeError("ENGINE_REGISTRY_MUST_EXPOSE_ATOMIC_REGISTER_MANY")
    if drive_service is not None and drive_access_token_provider is None:
        raise ValueError("DRIVE_ACCESS_TOKEN_PROVIDER_REQUIRED")
    if drive_service is None and drive_access_token_provider is not None:
        raise ValueError("DRIVE_API_SERVICE_REQUIRED_WITH_TOKEN_PROVIDER")

    # Build and validate every adapter before mutating the registry, so a bad
    # second service cannot leave the first product half-registered.
    engines: dict[str, Any] = {}
    if gmail_service is not None:
        engines["google.gmail"] = build_gmail_engine(gmail_service)
    if drive_service is not None:
        engines["google.drive"] = build_drive_engine(
            drive_service, drive_access_token_provider
        )

    # The registry performs conflict detection and insertion under one lock.
    # This prevents a Gmail+Drive batch from leaving only one product installed.
    return register_many(engines)


__all__ = [
    "build_gmail_engine",
    "build_drive_engine",
    "register_google_api_adapters",
]
