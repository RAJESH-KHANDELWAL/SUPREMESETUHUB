"""In-memory registry for canonical Google product definitions."""
from typing import Any

class GoogleProductRegistry:
    def __init__(self) -> None:
        self._products: dict[str, Any] = {}

    def register(self, product_id: str, definition: Any) -> None:
        key = product_id.strip().upper()
        if not key or key in self._products:
            raise ValueError("INVALID_OR_DUPLICATE_GOOGLE_PRODUCT_ID")
        self._products[key] = definition

    def get(self, product_id: str) -> Any | None:
        return self._products.get(product_id.strip().upper())

    def list_ids(self) -> tuple[str, ...]:
        return tuple(sorted(self._products))
