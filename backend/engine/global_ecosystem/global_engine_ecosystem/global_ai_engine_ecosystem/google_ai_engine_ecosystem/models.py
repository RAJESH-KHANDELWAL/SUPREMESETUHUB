"""Typed identities for the Google Gemini ENGINE provider."""
from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class GoogleGeminiEngineIdentity:
    provider_id: str = "google"
    adapter_provider_id: str = "google_gemini"
    layer: str = "ENGINE"
    capabilities: tuple[str, ...] = ("text", "chat")
    metadata: dict[str, Any] = field(default_factory=dict)
