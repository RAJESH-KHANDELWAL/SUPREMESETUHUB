"""Compatibility client backed by the canonical Google REST transport.

OAuth consent, token refresh and secret storage remain host-application duties.
"""
from __future__ import annotations

import re
from typing import Any, Callable
from urllib.parse import parse_qsl, urlencode, urlsplit

from .transport import (
    GoogleAPIRequestError,
    GoogleRESTAPIService,
    HTTPTransport,
)


class GoogleAPIError(RuntimeError):
    """Stable client-facing error shape with sanitized response details."""

    def __init__(self, status_code: int, message: str, response: Any = None) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.response = response


Transport = HTTPTransport


# Fixed GET targets. Directory data never supplies an authenticated URL.
METADATA_GETS = {
    "google_docs_ecosystem": ("https://docs.googleapis.com/v1/documents/{}", "documentId"),
    "google_sheets_ecosystem": ("https://sheets.googleapis.com/v4/spreadsheets/{}", "spreadsheetId"),
    "google_slides_ecosystem": ("https://slides.googleapis.com/v1/presentations/{}", "presentationId"),
    "google_forms_ecosystem": ("https://forms.googleapis.com/v1/forms/{}", "formId"),
    "google_calendar_ecosystem": ("https://www.googleapis.com/calendar/v3/calendars/{}", "id"),
    "google_tasks_ecosystem": ("https://tasks.googleapis.com/tasks/v1/users/@me/lists/{}", "id"),
    "google_classroom_ecosystem": ("https://classroom.googleapis.com/v1/courses/{}", "id"),
    "google_apps_script_ecosystem": ("https://script.googleapis.com/v1/projects/{}", "scriptId"),
    "google_bigquery_ecosystem": ("https://bigquery.googleapis.com/bigquery/v2/projects/{}/datasets/{}", "id"),
    "google_pub_sub_ecosystem": ("https://pubsub.googleapis.com/v1/projects/{}/topics/{}", "name"),
    "google_secret_manager_ecosystem": ("https://secretmanager.googleapis.com/v1/projects/{}/secrets/{}", "name"),
    "google_cloud_dns_ecosystem": ("https://dns.googleapis.com/dns/v1/projects/{}", "id"),
    "google_cloud_iam_ecosystem": ("https://iam.googleapis.com/v1/projects/{}/serviceAccounts/{}", "name"),
    "google_meet_ecosystem": ("https://meet.googleapis.com/v2/spaces/{}", "name"),
    "google_chat_ecosystem": ("https://chat.googleapis.com/v1/spaces/{}", "name"),
    "google_keep_ecosystem": ("https://keep.googleapis.com/v1/notes/{}", "name"),
}
RESOURCE_CHECKS = frozenset(METADATA_GETS) | {"google_compute_engine_ecosystem", "google_cloud_storage_ecosystem"}
ACCESS_CHECKS = RESOURCE_CHECKS | {"google_gmail_ecosystem", "google_drive_ecosystem"}


class GoogleAPIClient:
    """Authenticated Google API client sharing the ecosystem HTTP transport."""

    ALLOWED_METHODS = GoogleRESTAPIService.ALLOWED_METHODS

    def __init__(
        self,
        token_provider: Callable[[], str],
        *,
        transport: Transport | None = None,
        timeout: float = 20.0,
    ) -> None:
        if not callable(token_provider):
            raise TypeError("TOKEN_PROVIDER_MUST_BE_CALLABLE")
        if not isinstance(timeout, (int, float)) or timeout <= 0:
            raise ValueError("TIMEOUT_MUST_BE_POSITIVE")
        self._token_provider = token_provider
        self._transport = transport
        self._timeout = float(timeout)

    @staticmethod
    def _validate_url(url: str):
        parsed = urlsplit(url)
        host = (parsed.hostname or "").lower()
        if (
            parsed.scheme != "https"
            or not (host == "googleapis.com" or host.endswith(".googleapis.com"))
            or parsed.username
            or parsed.password
            or parsed.fragment
            or parsed.port not in (None, 443)
        ):
            raise ValueError("GOOGLE_API_URL_MUST_USE_HTTPS_GOOGLEAPIS_COM_HOST")
        return parsed

    def check_access(self, slug: str, resource: str | None = None) -> dict[str, Any]:
        """Perform one explicit metadata GET. Return no tokens or account data."""
        if slug in METADATA_GETS:
            template, field = METADATA_GETS[slug]
            parts = resource.split("/") if isinstance(resource, str) else []
            if len(parts) != template.count("{}") or any(
                not re.fullmatch(r"[A-Za-z0-9_@-][A-Za-z0-9_.@-]{0,253}", part)
                for part in parts
            ):
                raise ValueError("INVALID_RESOURCE")
            url = template.format(*parts)
            expected = resource
        elif slug == "google_gmail_ecosystem":
            url = "https://gmail.googleapis.com/gmail/v1/users/me/profile"
            field, expected = "emailAddress", None
        elif slug == "google_drive_ecosystem":
            url = "https://www.googleapis.com/drive/v3/about"
            field, expected = "kind", "drive#about"
        elif slug == "google_compute_engine_ecosystem":
            if not isinstance(resource, str) or not re.fullmatch(r"[a-z][a-z0-9-]{4,28}[a-z0-9]", resource):
                raise ValueError("PROJECT_ID_REQUIRED")
            url = f"https://compute.googleapis.com/compute/v1/projects/{resource}"
            field, expected = "name", resource
        elif slug == "google_cloud_storage_ecosystem":
            if not isinstance(resource, str) or not re.fullmatch(r"[a-z0-9][a-z0-9._-]{1,220}[a-z0-9]", resource):
                raise ValueError("BUCKET_NAME_REQUIRED")
            url = f"https://storage.googleapis.com/storage/v1/b/{resource}"
            field, expected = "name", resource
        else:
            raise ValueError("NO_ACCESS_CHECK_FOR_PRODUCT")
        try:
            result = self.request("GET", url, params={"fields": field})
        except GoogleAPIError as exc:
            return {"slug": slug, "verified": False, "status_code": exc.status_code}
        body = result["body"]
        value = body.get(field) if isinstance(body, dict) else None
        if slug in METADATA_GETS:
            # Some methods resolve aliases or return a canonical resource name.
            valid = isinstance(value, str) and bool(value.strip())
            if field in {"documentId", "spreadsheetId", "presentationId", "formId", "scriptId"}:
                valid = valid and value == expected
        else:
            valid = (isinstance(value, str) and "@" in value) if expected is None else value == expected
        return {"slug": slug, "verified": valid, "status_code": result["status_code"]}

    def request(
        self,
        method: str,
        url: str,
        *,
        params: dict[str, Any] | None = None,
        body: dict[str, Any] | list[Any] | None = None,
    ) -> dict[str, Any]:
        verb = str(method).upper().strip()
        if verb not in self.ALLOWED_METHODS:
            raise ValueError("GOOGLE_API_METHOD_NOT_ALLOWED")
        parsed = self._validate_url(url)

        token = self._token_provider()
        if not isinstance(token, str) or not token.strip():
            raise ValueError("GOOGLE_ACCESS_TOKEN_REQUIRED")

        service = GoogleRESTAPIService(
            transport=self._transport,
            timeout_seconds=self._timeout,
        )
        service.API_ROOT = f"{parsed.scheme}://{parsed.netloc}"
        query: dict[str, Any] = dict(parse_qsl(parsed.query, keep_blank_values=True))
        if params:
            query.update(params)
        path = parsed.path.lstrip("/") or ""
        try:
            return service.request_response(
                verb,
                path,
                access_token=token,
                query=query or None,
                body=body,
            )
        except GoogleAPIRequestError as exc:
            raise GoogleAPIError(exc.status_code, str(exc)) from None


__all__ = ["GoogleAPIClient", "GoogleAPIError", "Transport"]
