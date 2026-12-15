"""Read-only catalogue service for personal relationships."""
from .manager import get_catalog

def list_domain_areas() -> list[str]:
    return list(get_catalog()["domain_areas"])
