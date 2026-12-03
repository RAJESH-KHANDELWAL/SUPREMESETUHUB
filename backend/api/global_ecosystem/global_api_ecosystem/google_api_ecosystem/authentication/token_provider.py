"""Google API bearer-token provider contract; secrets remain host-managed."""
from typing import Protocol

class AccessTokenProvider(Protocol):
    def __call__(self) -> str: ...


def bearer_headers(token_provider: AccessTokenProvider) -> dict[str, str]:
    token = token_provider()
    if not isinstance(token, str) or not token.strip():
        raise ValueError("GOOGLE_ACCESS_TOKEN_REQUIRED")
    return {"Authorization": f"Bearer {token}", "Accept": "application/json"}
