"""Typed identity and capability metadata for Google Gemini ENGINE."""
from dataclasses import dataclass


@dataclass(frozen=True)
class GoogleGeminiIdentity:
    provider_id: str = "google"
    adapter_provider_id: str = "google_gemini"
    layer: str = "ENGINE"
    provider_name: str = "Google Gemini"
    capabilities: tuple[str, ...] = ("text", "chat", "generate")
