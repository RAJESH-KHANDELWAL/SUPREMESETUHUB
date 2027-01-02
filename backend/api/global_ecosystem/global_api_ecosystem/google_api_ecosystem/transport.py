"""Single shared HTTP transport for Google API adapters and clients."""
from __future__ import annotations

import json
import socket
from typing import Any, Callable
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


class GoogleAPIRequestError(RuntimeError):
    """Sanitized transport error; provider response bodies are never exposed."""

    def __init__(self, message: str, status_code: int = 0) -> None:
        super().__init__(message)
        self.status_code = status_code


MAX_REQUEST_BODY_BYTES = 10 * 1024 * 1024
MAX_RESPONSE_BODY_BYTES = 10 * 1024 * 1024


HTTPTransport = Callable[
    [str, str, dict[str, str], bytes | None, float],
    dict[str, Any],
]


class _NoRedirect(HTTPRedirectHandler):
    """Authenticated requests must stay on the selected endpoint."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def urlopen(request: Request, *, timeout: float):
    """Open a single request with redirects disabled, preserving the test hook."""
    return build_opener(_NoRedirect()).open(request, timeout=timeout)


def _urllib_transport(
    method: str,
    url: str,
    headers: dict[str, str],
    body: bytes | None,
    timeout: float,
) -> dict[str, Any]:
    request = Request(url, data=body, headers=headers, method=method)
    try:
        with urlopen(request, timeout=timeout) as response:
            raw = response.read(MAX_RESPONSE_BODY_BYTES + 1)
            if len(raw) > MAX_RESPONSE_BODY_BYTES:
                raise GoogleAPIRequestError("GOOGLE_API_RESPONSE_TOO_LARGE")
            text = raw.decode("utf-8") if raw else ""
            try:
                payload: Any = json.loads(text) if text else None
            except json.JSONDecodeError:
                payload = text
            return {
                "status_code": response.status,
                "headers": dict(response.headers),
                "body": payload,
            }
    except HTTPError as exc:
        raw = exc.read(MAX_RESPONSE_BODY_BYTES + 1)
        if len(raw) > MAX_RESPONSE_BODY_BYTES:
            raise GoogleAPIRequestError("GOOGLE_API_RESPONSE_TOO_LARGE") from None
        text = raw.decode("utf-8", errors="replace") if raw else ""
        try:
            payload = json.loads(text) if text else None
        except json.JSONDecodeError:
            payload = text
        return {
            "status_code": exc.code,
            "headers": dict(exc.headers or {}),
            "body": payload,
        }
    except (URLError, TimeoutError, socket.timeout, OSError):
        raise GoogleAPIRequestError("GOOGLE_API_NETWORK_OR_TIMEOUT_ERROR") from None


class GoogleRESTAPIService:
    API_ROOT = ""
    SERVICE_NAME = "Google API"
    TIMEOUT_SECONDS = 20
    ALLOWED_METHODS = frozenset({"GET", "POST", "PUT", "PATCH", "DELETE"})

    def __init__(
        self,
        *,
        transport: HTTPTransport | None = None,
        timeout_seconds: float | None = None,
    ) -> None:
        timeout = self.TIMEOUT_SECONDS if timeout_seconds is None else timeout_seconds
        if not isinstance(timeout, (int, float)) or timeout <= 0:
            raise ValueError("GOOGLE_API_TIMEOUT_MUST_BE_POSITIVE")
        self._transport = transport or _urllib_transport
        self._timeout_seconds = float(timeout)

    def status(self) -> dict[str, Any]:
        return {
            "provider": "Google",
            "service": self.SERVICE_NAME,
            "api_root": self.API_ROOT,
            "transport_available": True,
            "credential_required_per_request": True,
            "live_connection_verified": False,
        }

    def build_url(self, path: str, query: dict[str, Any] | None = None) -> str:
        if query is not None and not isinstance(query, dict):
            raise ValueError("GOOGLE_API_QUERY_PARAMETERS_MUST_BE_AN_OBJECT")
        if not isinstance(self.API_ROOT, str) or not self.API_ROOT.startswith("https://"):
            raise ValueError("HTTPS_API_ROOT_REQUIRED")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("API_PATH_REQUIRED")
        relative = path.lstrip("/")
        decoded_relative = unquote(relative)
        if (
            relative.startswith(("http:", "https:"))
            or any(part in {".", ".."} for part in decoded_relative.split("/"))
            or "\\" in decoded_relative
            or "?" in relative
            or "#" in relative
            or any(ord(char) < 32 or ord(char) == 127 for char in decoded_relative)
            or "?" in decoded_relative
            or "#" in decoded_relative
        ):
            raise ValueError("API_PATH_MUST_BE_RELATIVE")
        root = self.API_ROOT.rstrip("/")
        expected = urlsplit(root)
        host = (expected.hostname or "").lower()
        if (
            expected.scheme != "https"
            or not (host == "googleapis.com" or host.endswith(".googleapis.com"))
            or expected.username
            or expected.password
            or expected.port not in (None, 443)
            or expected.fragment
        ):
            raise ValueError("GOOGLE_API_ROOT_MUST_USE_HTTPS_GOOGLEAPIS_COM_HOST")
        url = f"{root}/{relative}"
        if query:
            url += "?" + urlencode(query, doseq=True)
        parsed = urlsplit(url)
        if parsed.scheme != "https" or parsed.netloc != expected.netloc or parsed.fragment:
            raise ValueError("GOOGLE_API_HOST_MISMATCH")
        return url

    def request_response(
        self,
        method: str,
        path: str,
        *,
        access_token: str,
        query: dict[str, Any] | None = None,
        body: dict[str, Any] | list[Any] | None = None,
        headers: dict[str, str] | None = None,
    ) -> dict[str, Any]:
        verb = str(method).upper().strip()
        if verb not in self.ALLOWED_METHODS:
            raise ValueError("UNSUPPORTED_HTTP_METHOD")
        if (
            not isinstance(access_token, str)
            or not access_token.strip()
            or any(ch in access_token for ch in ("\r", "\n"))
        ):
            raise ValueError("GOOGLE_OAUTH_ACCESS_TOKEN_REQUIRED")

        if headers is not None and not isinstance(headers, dict):
            raise ValueError("GOOGLE_API_HEADERS_MUST_BE_AN_OBJECT")

        request_headers = {
            "Authorization": f"Bearer {access_token}",
            "Accept": "application/json",
        }
        for name, value in (headers or {}).items():
            if (
                not isinstance(name, str)
                or not isinstance(value, str)
                or not name.strip()
                or any(ch in name + value for ch in ("\r", "\n"))
                or name.casefold() in {"authorization", "host", "content-length"}
            ):
                raise ValueError("INVALID_OR_RESERVED_HTTP_HEADER")
            request_headers[name] = value

        payload = None
        if body is not None:
            request_headers["Content-Type"] = "application/json"
            try:
                payload = json.dumps(body, separators=(",", ":")).encode("utf-8")
            except (TypeError, ValueError):
                raise ValueError("GOOGLE_API_REQUEST_BODY_MUST_BE_JSON_SERIALIZABLE") from None
            if len(payload) > MAX_REQUEST_BODY_BYTES:
                raise ValueError("GOOGLE_API_REQUEST_BODY_TOO_LARGE")

        request_url = self.build_url(path, query)
        try:
            result = self._transport(
                verb,
                request_url,
                request_headers,
                payload,
                self._timeout_seconds,
            )
        except GoogleAPIRequestError:
            raise
        except (TimeoutError, socket.timeout):
            raise GoogleAPIRequestError("GOOGLE_API_TIMEOUT") from None
        except Exception:
            raise GoogleAPIRequestError("GOOGLE_API_TRANSPORT_ERROR") from None

        if not isinstance(result, dict):
            raise GoogleAPIRequestError("GOOGLE_API_INVALID_TRANSPORT_RESPONSE")
        try:
            status = int(result.get("status_code", 0))
        except (TypeError, ValueError):
            status = 0
        if status < 200 or status >= 300:
            raise GoogleAPIRequestError(f"GOOGLE_API_HTTP_ERROR:{status}", status)
        return {
            "status_code": status,
            "headers": dict(result.get("headers") or {}),
            "body": result.get("body"),
        }

    def request(
        self,
        method: str,
        path: str,
        *,
        access_token: str,
        query: dict[str, Any] | None = None,
        body: dict[str, Any] | list[Any] | None = None,
        headers: dict[str, str] | None = None,
    ) -> Any:
        return self.request_response(
            method,
            path,
            access_token=access_token,
            query=query,
            body=body,
            headers=headers,
        )["body"]


__all__ = ["GoogleAPIRequestError", "GoogleRESTAPIService", "HTTPTransport"]
