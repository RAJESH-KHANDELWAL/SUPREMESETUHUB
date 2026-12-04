"""API event envelope contract; event transport is not configured."""
from dataclasses import dataclass
from typing import Any

@dataclass(frozen=True)
class APIEventEnvelope:
    event_id: str
    event_type: str
    occurred_at: str
    payload: dict[str, Any]
