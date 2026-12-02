"""Non-authenticating identity reference; credentials are handled by API/security layers."""
from dataclasses import dataclass

@dataclass(frozen=True)
class EntityIdentityReference:
    entity_id: str
    namespace: str
    issuer: str | None = None

    def __post_init__(self) -> None:
        if not self.entity_id.strip() or not self.namespace.strip():
            raise ValueError("entity_id and namespace are required")
