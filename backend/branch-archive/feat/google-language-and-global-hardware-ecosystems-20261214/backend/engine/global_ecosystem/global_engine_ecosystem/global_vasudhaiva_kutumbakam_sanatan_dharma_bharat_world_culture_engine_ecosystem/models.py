"""Provider descriptor models for the cultural knowledge ENGINE."""
from dataclasses import dataclass, field
from typing import Any

@dataclass(frozen=True)
class EngineDescriptor:
    engine_id: str
    name: str
    provider: str = "GLOBAL_CULTURAL_KNOWLEDGE"
    capabilities: tuple[str, ...] = ("DOMAIN_DISCOVERY", "FOUNDATIONAL_SEARCH")
    metadata: dict[str, Any] = field(default_factory=dict)
