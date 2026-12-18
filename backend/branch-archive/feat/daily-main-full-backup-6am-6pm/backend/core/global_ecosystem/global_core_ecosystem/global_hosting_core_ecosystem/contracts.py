"""Shared provider and tenant-context contracts for Hosting Core."""
from dataclasses import dataclass
from typing import Any, Protocol


class HostingProvider(Protocol):
    provider_id: str

    def capabilities(self) -> dict[str, Any]: ...


@dataclass(frozen=True)
class TenantContext:
    tenant_id: str
    actor_id: str

    def validate(self):
        if not isinstance(self.tenant_id, str) or not self.tenant_id.strip():
            raise ValueError("TENANT_ID_REQUIRED")
        if not isinstance(self.actor_id, str) or not self.actor_id.strip():
            raise ValueError("ACTOR_ID_REQUIRED")
        return None
