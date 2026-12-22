"""Evidence-gated host-injected runtime adapter for a Google product."""
from __future__ import annotations

from typing import Any, Callable

from ..documented_product_runtime_adapters import (
    get_documented_product_adapter_for_package,
    list_documented_product_adapters,
)

PACKAGE = __package__.rsplit(".", 1)[-1]
PRODUCT_ID = next(
    row["product_id"]
    for row in list_documented_product_adapters()
    if row["folder"] == PACKAGE
)


def create_engine(handler: Callable[[str, dict[str, Any]], Any] | None = None):
    """Build this product adapter with an optional authorized host handler."""
    return get_documented_product_adapter_for_package(PACKAGE, handler)


def health() -> dict[str, Any]:
    """Report configuration state without claiming live connectivity."""
    return create_engine().health()


def execute(
    capability: str,
    payload: dict[str, Any] | None = None,
    *,
    handler: Callable[[str, dict[str, Any]], Any] | None = None,
) -> Any:
    """Execute only a matrix-declared capability through an injected handler."""
    return create_engine(handler).execute(capability, payload)
