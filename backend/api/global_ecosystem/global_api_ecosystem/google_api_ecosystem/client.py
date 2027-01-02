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
        if slug == "google_gmail_ecosystem":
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
