"""Flat, metadata-only contracts for a Google product Core package."""
from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime, timezone
import json
from pathlib import Path
from .ecosystem_config import PRODUCT_ID, PRODUCT_NAME, CATEGORY, API_NAME, AVAILABILITY, LIVE_CONNECTION_ENABLED

DESTRUCTIVE_CAPABILITIES = {"delete", "publish", "billing", "admin", "write"}
LIFECYCLE_STATES = ("DISCOVERED", "CATALOGED", "ELIGIBILITY_REVIEW", "ADAPTER_PENDING", "CONNECTED", "SUSPENDED", "DEPRECATED", "DISCONTINUED")
REQUIRED_PRODUCT_FIELDS = ("provider", "product_id", "product_name", "category", "availability")

@dataclass(frozen=True)
class ProductDescriptor:
    product_id: str
    name: str
    category: str
    api_name: str | None
    availability: str

def product_descriptor() -> ProductDescriptor:
    return ProductDescriptor(PRODUCT_ID, PRODUCT_NAME, CATEGORY, API_NAME, AVAILABILITY)

def capabilities() -> dict:
    return {"product_id": PRODUCT_ID, "api_name": API_NAME, "availability": AVAILABILITY, "write_enabled": False, "admin_enabled": False, "live": LIVE_CONNECTION_ENABLED}

def make_event(event_type: str, tenant_id: str, payload: dict | None = None) -> dict:
    if not event_type or not tenant_id:
        raise ValueError("event_type and tenant_id required")
    return {"provider": "google", "product_id": PRODUCT_ID, "event_type": event_type, "tenant_id": tenant_id, "occurred_at": datetime.now(timezone.utc).isoformat(), "payload": dict(payload or {})}

def transition(current: str, target: str) -> dict:
    if current not in LIFECYCLE_STATES or target not in LIFECYCLE_STATES:
        raise ValueError("unknown lifecycle state")
    return {"from": current, "to": target, "requires_external_verification": target == "CONNECTED"}

def validate_product_metadata(metadata: dict) -> bool:
    missing = [field for field in REQUIRED_PRODUCT_FIELDS if not metadata.get(field)]
    if missing:
        raise ValueError("missing: " + ", ".join(missing))
    if metadata["provider"] != "google":
        raise ValueError("provider mismatch")
    return True

def evaluate_capability(capability: str, authorized: bool = False, consent: bool = False) -> dict:
    if not authorized:
        return {"allowed": False, "reason": "APPLICATION_AUTHORIZATION_REQUIRED"}
    if capability in DESTRUCTIVE_CAPABILITIES and not consent:
        return {"allowed": False, "reason": "EXPLICIT_CONSENT_REQUIRED"}
    return {"allowed": True, "reason": "APPLICATION_LAYER_AUTHORIZED"}

class ProductCoreService:
    """Read local metadata only; no live provider requests."""
    def describe(self) -> dict:
        manifest_path = Path(__file__).with_name("ecosystem_manifest.json")
        return json.loads(manifest_path.read_text(encoding="utf-8"))
    def readiness(self) -> dict:
        manifest = self.describe()
        catalog_only = not manifest.get("api") or manifest.get("integration_mode") in ("PRODUCT_INFORMATION_ONLY", "SDK_INTEGRATION")
        return {"product_id": manifest["product_id"], "catalog_ready": True, "live_connection": False, "status": "CATALOG_ONLY" if catalog_only else "ADAPTER_NOT_VERIFIED"}
