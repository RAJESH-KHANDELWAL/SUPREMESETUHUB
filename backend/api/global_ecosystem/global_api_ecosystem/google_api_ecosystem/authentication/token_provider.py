"""Google API bearer-token provider contract; secrets remain host-managed."""
from __future__ import annotations

import re
from typing import Protocol


class AccessTokenProvider(Protocol):
    """Callable that returns a currently valid OAuth access token."""

    def __call__(self) -> str: ...


_BEARER_TOKEN_PATTERN = re.compile(r"[A-Za-z0-9\-._~+/]+=*")


def bearer_headers(token_provider: AccessTokenProvider) -> dict[str, str]:
    """Resolve a token and safely build authorization headers.

    Token acquisition, refresh, and secret storage belong to the host application.
    Accept only the RFC 6750 b64token character set; this rejects whitespace,
    control characters, header-injection payloads, and malformed providers.
    """
    if not callable(token_provider):
        raise TypeError("GOOGLE_ACCESS_TOKEN_PROVIDER_MUST_BE_CALLABLE")
    token = token_provider()
    if not isinstance(token, str) or not _BEARER_TOKEN_PATTERN.fullmatch(token):
        raise ValueError("GOOGLE_ACCESS_TOKEN_REQUIRED")
    return {"Authorization": f"Bearer {token}", "Accept": "application/json"}


__all__ = ["AccessTokenProvider", "bearer_headers"]
