"""Tenant-scoped, provider-neutral People Core event envelope."""
from datetime import datetime, timezone


def make_event(event_type: str, tenant_id: str, payload: dict | None = None) -> dict:
    if not event_type or not tenant_id:
        raise ValueError("event_type and tenant_id are required")
    return {
        "provider": "google",
        "product_id": "contacts",
        "core_family": "people",
        "event_type": event_type,
        "tenant_id": tenant_id,
        "occurred_at": datetime.now(timezone.utc).isoformat(),
        "payload": dict(payload or {}),
    }
