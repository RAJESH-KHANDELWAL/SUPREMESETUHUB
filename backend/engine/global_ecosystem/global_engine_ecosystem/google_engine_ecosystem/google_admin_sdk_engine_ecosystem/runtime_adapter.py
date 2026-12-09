"""Host-injected runtime adapter for Google google workspace admin.

This adapter exposes only capabilities backed by the Google ENGINE evidence
matrix. Supply an authorized provider handler at runtime; no credentials,
network calls, or live connection are assumed by this module.
"""
from __future__ import annotations

from typing import Any, Callable

from ..product_engine_registry import get_product_engine

PRODUCT_ID = "google_workspace_admin"
PACKAGE = "google_admin_sdk_engine_ecosystem"


def create_engine(handler: Callable[[str, dict[str, Any]], Any] | None = None):
    """Build this product's evidence-gated engine with an optional host handler."""
    return get_product_engine(PRODUCT_ID, handler)


def health() -> dict[str, Any]:
    """Return configuration status without probing or claiming live connectivity."""
    return create_engine().health()


def execute(
    capability: str,
    payload: dict[str, Any] | None = None,
    *,
    handler: Callable[[str, dict[str, Any]], Any] | None = None,
) -> Any:
    """Execute a declared capability through an explicitly injected host handler."""
    return create_engine(handler).execute(capability, payload)
