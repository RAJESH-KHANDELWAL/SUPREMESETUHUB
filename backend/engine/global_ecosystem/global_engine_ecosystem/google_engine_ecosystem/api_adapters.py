"""Explicit ENGINE-to-API adapter wiring for supported Google products.

API services and token providers are injected by the host application. This
module never creates OAuth credentials, stores tokens, or claims live access.
"""
from __future__ import annotations

from typing import Any, Callable
from urllib.parse import unquote, urlsplit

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
        for field in ("to", "subject", "body"):
            value = payload.get(field)
            if not isinstance(value, str) or not value.strip():
                raise ValueError("GMAIL_SEND_" + field.upper() + "_REQUIRED")
        cc = payload.get("cc")
        if cc is not None and not isinstance(cc, str):
            raise TypeError("GMAIL_SEND_CC_MUST_BE_STRING")
        # Normalize address/header fields, but preserve the message body verbatim.
        cc = cc.strip() or None if cc is not None else None
        return send_email(
            to=payload["to"].strip(),
            subject=payload["subject"].strip(),
            body=payload["body"],
            cc=cc,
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
        if not isinstance(method, str) or not isinstance(path, str) or not path.strip():
            raise ValueError("DRIVE_REQUEST_METHOD_AND_PATH_REQUIRED")
        method = method.strip().upper()
        if method not in {"GET", "POST", "PUT", "PATCH", "DELETE"}:
            raise ValueError("DRIVE_REQUEST_METHOD_NOT_SUPPORTED")
        path = path.strip()
        parsed_path = urlsplit(path)
        decoded_path = unquote(parsed_path.path)
        relative_path = decoded_path.lstrip("/")
        if (
            parsed_path.scheme
            or parsed_path.netloc
            or parsed_path.query
            or parsed_path.fragment
            or decoded_path.startswith("//")
            or decoded_path.startswith("\\")
            or any(part == ".." for part in relative_path.split("/"))
            or "\\" in decoded_path
            or any(ord(character) < 32 for character in decoded_path)
            or any(ord(character) < 32 for character in path)
        ):
            raise ValueError("DRIVE_REQUEST_PATH_MUST_BE_RELATIVE")
        query = payload.get("query")
        body = payload.get("body")
        if query is not None and not isinstance(query, dict):
            raise TypeError("DRIVE_REQUEST_QUERY_MUST_BE_A_DICTIONARY")
        if body is not None and not isinstance(body, (dict, list)):
            raise TypeError("DRIVE_REQUEST_BODY_MUST_BE_A_DICTIONARY_OR_LIST")
        token = access_token_provider()
        if not isinstance(token, str) or not token.strip():
            raise RuntimeError("DRIVE_ACCESS_TOKEN_PROVIDER_RETURNED_NO_TOKEN")
        return request(
            method,
            path,
            access_token=token,
            query=query,
            body=body,
        )

    return GoogleDriveEngine(dispatch)




def build_calendar_engine(
    api_service: Any,
    access_token_provider: Callable[[], str],
):
    """Bind a deliberately small, documented Calendar REST surface to ENGINE."""
    from .google_calendar_engine_ecosystem.engine import ProviderEngine

    request = getattr(api_service, "request", None)
    if not callable(request):
        raise TypeError("CALENDAR_API_SERVICE_MUST_EXPOSE_REQUEST")
    if not callable(access_token_provider):
        raise TypeError("CALENDAR_ACCESS_TOKEN_PROVIDER_MUST_BE_CALLABLE")

    from urllib.parse import quote

    def required_id(payload: dict[str, Any], field: str) -> str:
        value = payload.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError("CALENDAR_" + field.upper() + "_REQUIRED")
        return quote(value.strip(), safe="")

    def dispatch(operation: str, payload: dict[str, Any]) -> Any:
        if not isinstance(payload, dict):
            raise TypeError("CALENDAR_PAYLOAD_MUST_BE_A_DICTIONARY")
        allowed_operations = {
            "list_events", "get_event", "create_event", "update_event",
            "patch_event", "delete_event", "list_calendars", "get_calendar",
            "freebusy",
        }
        if operation not in allowed_operations:
            raise ValueError("CALENDAR_ENGINE_OPERATION_NOT_SUPPORTED")
        if set(payload) - {"calendar_id", "event_id", "query", "body"}:
            raise ValueError("CALENDAR_REQUEST_PAYLOAD_CONTAINS_UNSUPPORTED_FIELDS")

        query = payload.get("query")
        body = payload.get("body")
        if query is not None and not isinstance(query, dict):
            raise TypeError("CALENDAR_REQUEST_QUERY_MUST_BE_A_DICTIONARY")
        if body is not None and not isinstance(body, (dict, list)):
            raise TypeError("CALENDAR_REQUEST_BODY_MUST_BE_A_DICTIONARY_OR_LIST")

        calendar_id = required_id(payload, "calendar_id") if operation not in {
            "list_calendars", "freebusy"
        } else None
        event_id = required_id(payload, "event_id") if operation in {
            "get_event", "update_event", "patch_event", "delete_event"
        } else None

        routes = {
            "list_calendars": ("GET", "/users/me/calendarList", False),
            "get_calendar": ("GET", f"/calendars/{calendar_id}", False),
            "list_events": ("GET", f"/calendars/{calendar_id}/events", False),
            "get_event": ("GET", f"/calendars/{calendar_id}/events/{event_id}", False),
            "create_event": ("POST", f"/calendars/{calendar_id}/events", True),
            "update_event": ("PUT", f"/calendars/{calendar_id}/events/{event_id}", True),
            "patch_event": ("PATCH", f"/calendars/{calendar_id}/events/{event_id}", True),
            "delete_event": ("DELETE", f"/calendars/{calendar_id}/events/{event_id}", False),
            "freebusy": ("POST", "/freeBusy", True),
        }
        method, path, body_required = routes[operation]
        if body_required and not isinstance(body, dict):
            raise ValueError("CALENDAR_REQUEST_BODY_REQUIRED")
        if operation == "freebusy" and not isinstance(body.get("items"), list):
            raise ValueError("CALENDAR_FREEBUSY_ITEMS_REQUIRED")

        token = access_token_provider()
        if not isinstance(token, str) or not token.strip():
            raise RuntimeError("CALENDAR_ACCESS_TOKEN_PROVIDER_RETURNED_NO_TOKEN")
        return request(method, path, access_token=token, query=query, body=body)

    return ProviderEngine(dispatch)


def register_google_api_adapters(
    registry: Any,
    *,
    gmail_service: Any | None = None,
    drive_service: Any | None = None,
    drive_access_token_provider: Callable[[], str] | None = None,
    calendar_service: Any | None = None,
    calendar_access_token_provider: Callable[[], str] | None = None,
) -> dict[str, Any]:
    """Register only explicitly supplied API services in an ENGINE registry."""
    register_many = getattr(registry, "register_many", None)
    if not callable(register_many):
        raise TypeError("ENGINE_REGISTRY_MUST_EXPOSE_ATOMIC_REGISTER_MANY")
    if drive_service is not None and drive_access_token_provider is None:
        raise ValueError("DRIVE_ACCESS_TOKEN_PROVIDER_REQUIRED")
    if drive_service is None and drive_access_token_provider is not None:
        raise ValueError("DRIVE_API_SERVICE_REQUIRED_WITH_TOKEN_PROVIDER")
    if calendar_service is not None and calendar_access_token_provider is None:
        raise ValueError("CALENDAR_ACCESS_TOKEN_PROVIDER_REQUIRED")
    if calendar_service is None and calendar_access_token_provider is not None:
        raise ValueError("CALENDAR_API_SERVICE_REQUIRED_WITH_TOKEN_PROVIDER")

    # Build and validate every adapter before mutating the registry, so a bad
    # second service cannot leave the first product half-registered.
    engines: dict[str, Any] = {}
    if gmail_service is not None:
        engines["google.gmail"] = build_gmail_engine(gmail_service)
    if drive_service is not None:
        engines["google.drive"] = build_drive_engine(
            drive_service, drive_access_token_provider
        )
    if calendar_service is not None:
        engines["google.calendar"] = build_calendar_engine(
            calendar_service, calendar_access_token_provider
        )

    # The registry performs conflict detection and insertion under one lock.
    # This prevents a Gmail+Drive batch from leaving only one product installed.
    return register_many(engines)


__all__ = [
    "build_gmail_engine",
    "build_drive_engine",
    "build_calendar_engine",
    "register_google_api_adapters",
]
