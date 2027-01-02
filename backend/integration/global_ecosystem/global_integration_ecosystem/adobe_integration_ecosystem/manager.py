"""Resolve the registered Adobe integration and its capabilities."""

from backend.integration.registry import IntegrationRegistry


def get_provider():
    provider = IntegrationRegistry().get("ADOBE")
    if provider is None:
        raise LookupError("Adobe provider missing")
    return provider
