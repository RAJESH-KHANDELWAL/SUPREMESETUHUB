"""Google Cloud DNS adapter boundary with explicit client injection.

This module deliberately contains no SDK initialization or credential loading.
A production Google Cloud DNS client must be constructed by the application
using its approved secret manager/workload identity and injected here.
"""
from __future__ import annotations

from typing import Any

from ..models import DNSRecord


class GoogleDNSEcosystem:
    """Safe adapter boundary for Google Cloud DNS operations."""

    provider_id = "google"
    display_name = "Google Cloud DNS"
    capabilities = ("authoritative-dns", "managed-zones", "record-sets")

    def __init__(self, client: Any = None):
        self._client = client

    def describe(self) -> dict[str, Any]:
        return {
            "provider_id": self.provider_id,
            "display_name": self.display_name,
            "capabilities": list(self.capabilities),
            "connection_status": "client_injected_not_verified" if self._client else "not_configured",
            "live_connection_verified": False,
        }

    def list_records(self, zone_id: str):
        if not isinstance(zone_id, str) or not zone_id.strip():
            raise ValueError("zone_id is required")
        if self._client is None:
            raise RuntimeError("Google Cloud DNS client is not configured")
        return self._client.list_records(zone_id.strip())

    def apply_change(
        self,
        zone_id: str,
        action: str,
        record: DNSRecord,
        *,
        approved: bool = False,
    ):
        if not isinstance(zone_id, str) or not zone_id.strip():
            raise ValueError("zone_id is required")
        if action not in {"CREATE", "UPDATE", "DELETE"}:
            raise ValueError("Unsupported DNS action")
        if not isinstance(record, DNSRecord):
            raise TypeError("record must be a DNSRecord")
        record.validate()
        if not approved:
            raise PermissionError("Explicit approval is required for DNS mutations")
        if self._client is None:
            raise RuntimeError("Google Cloud DNS client is not configured")
        return self._client.apply_change(zone_id.strip(), action, record.to_dict())
