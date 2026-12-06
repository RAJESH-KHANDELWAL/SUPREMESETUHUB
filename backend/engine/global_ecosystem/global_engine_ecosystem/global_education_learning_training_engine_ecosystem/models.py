"""Typed descriptors owned by the GLOBAL EDUCATION LEARNING TRAINING ENGINE."""
from dataclasses import dataclass, field
from typing import Any

@dataclass(frozen=True)
class EngineDescriptor:
    engine_id: str
    name: str
    provider: str = "GLOBAL_EDUCATION_LEARNING_TRAINING"
    capabilities: tuple[str, ...] = ("EXECUTION_BOUNDARY", "HANDLER_INJECTION")
    metadata: dict[str, Any] = field(default_factory=dict)
