"""Small, injectable HTTP client for Google APIs.

The client owns HTTP transport and bearer-token injection only. OAuth consent,
refresh-token persistence and secret management must be supplied by the host
application; this module never stores credentials.
"""
from __future__ import annotations

import json
from typing import Any, Callable
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from urllib.parse import urlsplit


class GoogleAPIError(RuntimeError):
    def __init__(self, status_code: int, message: str, response: Any = None) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.response = response


Transport = Callable[[str, str, dict[str, str], bytes | None, float], dict[str, Any]]


def _urllib_transport(method: str, url: str, headers: dict[str, str],
                      body: bytes | None, timeout: float) -> dict[str, Any]:
    request = Request(url, data=body, headers=headers, method=method)
    try:
        with urlopen(request, timeout=timeout) as response:
            raw = response.read()
            text = raw.decode("utf-8") if raw else ""
            try:
                payload: Any = json.loads(text) if text else None
            except json.JSONDecodeError:
                payload = text
            return {"status_code": response.status, "headers": dict(response.headers), "body": payload}
    except HTTPError as exc:
        raw = exc.read()
        text = raw.decode("utf-8", errors="replace") if raw else ""
        try:
            payload = json.loads(text) if text else None
        except json.JSONDecodeError:
            payload = text
        return {"status_code": exc.code, "headers": dict(exc.headers or {}), "body": payload}
    except URLError as exc:
        raise GoogleAPIError(0, f"GOOGLE_API_TRANSPORT_ERROR: {exc.reason}") from exc


class GoogleAPIClient:
    """Authenticated Google API client with an injectable transport for tests."""

    ALLOWED_METHODS = frozenset({"GET", "POST", "PUT", "PATCH", "DELETE"})

    def __init__(self, token_provider: Callable[[], str], *,
                 transport: Transport = _urllib_transport, timeout: float = 20.0) -> None:
        if not callable(token_provider):
            raise TypeError("TOKEN_PROVIDER_MUST_BE_CALLABLE")
        if timeout <= 0:
            raise ValueError("TIMEOUT_MUST_BE_POSITIVE")
        self._token_provider = token_provider
        self._transport = transport
        self._timeout = timeout

    @staticmethod
    def _validate_url(url: str) -> None:
        parsed = urlsplit(url)
        host = (parsed.hostname or "").lower()
        if parsed.scheme != "https" or not (host == "googleapis.com" or host.endswith(".googleapis.com")):
            raise ValueError("GOOGLE_API_URL_MUST_USE_HTTPS_GOOGLEAPIS_COM_HOST")
        if parsed.username or parsed.password or parsed.fragment:
            raise ValueError("GOOGLE_API_URL_CONTAINS_UNSUPPORTED_COMPONENTS")

    def request(self, method: str, url: str, *,
                params: dict[str, str] | None = None,
                body: dict[str, Any] | list[Any] | None = None) -> dict[str, Any]:
        verb = method.upper().strip()
        if verb not in self.ALLOWED_METHODS:
            raise ValueError("GOOGLE_API_METHOD_NOT_ALLOWED")
        self._validate_url(url)
        if params:
            from urllib.parse import urlencode
            url += ("&" if "?" in url else "?") + urlencode(params, doseq=True)
        token = self._token_provider()
        if not isinstance(token, str) or not token.strip():
            raise ValueError("GOOGLE_ACCESS_TOKEN_REQUIRED")
        headers = {"Authorization": f"Bearer {token}", "Accept": "application/json"}
        payload = None
        if body is not None:
            headers["Content-Type"] = "application/json"
            payload = json.dumps(body, separators=(",", ":")).encode("utf-8")
        result = self._transport(verb, url, headers, payload, self._timeout)
        status = int(result.get("status_code", 0))
        if status < 200 or status >= 300:
            raise GoogleAPIError(status, f"GOOGLE_API_HTTP_{status}", result.get("body"))
        return {"status_code": status, "headers": dict(result.get("headers") or {}),
                "body": result.get("body")}
