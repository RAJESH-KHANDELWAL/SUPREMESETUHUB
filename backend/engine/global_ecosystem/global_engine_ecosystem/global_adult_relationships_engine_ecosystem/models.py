"""Typed descriptors for the adult-relationships ENGINE layer."""
from dataclasses import dataclass, field
from typing import Any

@dataclass(frozen=True)
class EngineDescriptor:
    engine_id: str
    name: str
    provider: str = "GLOBAL_ADULT_RELATIONSHIPS"
    capabilities: tuple[str, ...] = ("ROUTING", "HANDLER_INJECTION")
    metadata: dict[str, Any] = field(default_factory=dict)
