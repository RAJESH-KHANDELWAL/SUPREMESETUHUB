"""Google API bearer-token provider contract; secrets remain host-managed."""
from __future__ import annotations

from typing import Protocol


class AccessTokenProvider(Protocol):
    """Callable that returns a currently valid OAuth access token."""

    def __call__(self) -> str: ...


def bearer_headers(token_provider: AccessTokenProvider) -> dict[str, str]:
    """Resolve a token and safely build authorization headers.

    Token acquisition, refresh, and secret storage belong to the host application.
    Reject control characters and surrounding whitespace rather than silently
    changing a credential supplied by the host.
    """
    if not callable(token_provider):
        raise TypeError("GOOGLE_ACCESS_TOKEN_PROVIDER_MUST_BE_CALLABLE")
    token = token_provider()
    if (
        not isinstance(token, str)
        or not token
        or token != token.strip()
        or any(ord(character) < 32 or ord(character) == 127 for character in token)
    ):
        raise ValueError("GOOGLE_ACCESS_TOKEN_REQUIRED")
    return {"Authorization": f"Bearer {token}", "Accept": "application/json"}


__all__ = ["AccessTokenProvider", "bearer_headers"]
