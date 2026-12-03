"""Shared provider and capability contracts for Hosting Core."""
from typing import Any, Protocol
class HostingProvider(Protocol):
    provider_id: str
    def capabilities(self) -> dict[str, Any]: ...
