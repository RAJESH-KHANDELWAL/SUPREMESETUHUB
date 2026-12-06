"""Typed descriptors owned by the GLOBAL AGRICULTURE FOOD NATURAL RESOURCES HUMAN ANIMAL ENGINE."""
from dataclasses import dataclass, field
from typing import Any

@dataclass(frozen=True)
class EngineDescriptor:
    engine_id: str
    name: str
    provider: str = "GLOBAL_AGRICULTURE_FOOD_NATURAL_RESOURCES_HUMAN_ANIMAL"
    capabilities: tuple[str, ...] = ("EXECUTION_BOUNDARY", "HANDLER_INJECTION")
    metadata: dict[str, Any] = field(default_factory=dict)
