"""Tests for the injected-client Google Cloud DNS adapter boundary."""
import pytest
from backend.dns.global_ecosystem.global_dns_ecosystem.google_dns.service import GoogleDNSEcosystem


def test_dns_adapter_describes_google_capabilities_without_live_connection():
    result = GoogleDNSEcosystem().describe()
    assert result["provider_id"] == "google"
    assert "managed-zones" in result["capabilities"]
    assert result["live_connection_verified"] is False


def test_dns_adapter_requires_zone_identifier():
    with pytest.raises(ValueError, match="zone_id is required"):
        GoogleDNSEcosystem().list_records("  ")


def test_dns_adapter_does_not_claim_client_when_unconfigured():
    with pytest.raises(RuntimeError, match="client is not configured"):
        GoogleDNSEcosystem().list_records("zone-1")
