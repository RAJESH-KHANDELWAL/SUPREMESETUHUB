"""Public service facade for this API category package."""
from __future__ import annotations
from typing import Any
from ..manager import get_manager

class CategoryAPIService:
    def status(self) -> dict[str, Any]:
        return get_manager().status()

def get_service() -> CategoryAPIService:
    return CategoryAPIService()

__all__ = ["CategoryAPIService", "get_service"]
