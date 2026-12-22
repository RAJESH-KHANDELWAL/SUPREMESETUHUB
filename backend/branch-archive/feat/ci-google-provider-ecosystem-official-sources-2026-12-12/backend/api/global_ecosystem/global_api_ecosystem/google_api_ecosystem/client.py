"""Compatibility client backed by the canonical Google REST transport.

OAuth consent, token refresh and secret storage remain host-application duties.
"""
from __future__ import annotations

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
