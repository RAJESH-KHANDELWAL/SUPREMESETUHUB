"""Typed metadata records owned by the infrastructure ENGINE boundary."""
from dataclasses import dataclass, field
from typing import Any

@dataclass(frozen=True)
class InfrastructureExecutionDescriptor:
    execution_id: str
    operation: str
    capabilities: tuple[str, ...] = ("STATUS",)
    metadata: dict[str, Any] = field(default_factory=dict)
