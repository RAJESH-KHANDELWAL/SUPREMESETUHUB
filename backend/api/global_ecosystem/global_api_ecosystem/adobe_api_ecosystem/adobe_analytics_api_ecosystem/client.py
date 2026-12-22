"""Thin Adobe Analytics API 2.0 transport adapter; operations are contract-driven."""
from __future__ import annotations
from ..shared.auth import AccessTokenProvider
from ..shared.client import AdobeApiClient

class AdobeAnalyticsClient(AdobeApiClient):
    """Transport wrapper; callers must supply company-scoped base URL and token provider."""
    def __init__(self, *, base_url: str, token_provider: AccessTokenProvider, timeout: float = 20.0) -> None:
        super().__init__(base_url=base_url, token_provider=token_provider, timeout=timeout)
