"""Offline tests for the Google Cloud DNS adapter boundary."""
import unittest

from ..models import DNSRecord
from .service import GoogleDNSEcosystem


class FakeGoogleDNSClient:
    def __init__(self):
        self.changes = []

    def list_records(self, zone_id):
        return [{"zone_id": zone_id, "type": "A"}]

    def apply_change(self, zone_id, action, record):
        self.changes.append((zone_id, action, record))
        return {"success": True, "change_id": "fake-change"}


class GoogleDNSEcosystemTests(unittest.TestCase):
    def test_default_status_is_not_configured_or_verified(self):
        status = GoogleDNSEcosystem().describe()
        self.assertEqual(status["connection_status"], "not_configured")
        self.assertFalse(status["live_connection_verified"])

    def test_list_records_fails_closed_without_client(self):
        with self.assertRaises(RuntimeError):
            GoogleDNSEcosystem().list_records("zone-1")

    def test_approved_change_uses_injected_client(self):
        client = FakeGoogleDNSClient()
        adapter = GoogleDNSEcosystem(client)
        record = DNSRecord("www.example.com", "A", "192.0.2.10")
        result = adapter.apply_change("zone-1", "CREATE", record, approved=True)
        self.assertTrue(result["success"])
        self.assertEqual(client.changes[0][0:2], ("zone-1", "CREATE"))

    def test_change_requires_explicit_approval(self):
        adapter = GoogleDNSEcosystem(FakeGoogleDNSClient())
        record = DNSRecord("www.example.com", "A", "192.0.2.10")
        with self.assertRaises(PermissionError):
            adapter.apply_change("zone-1", "CREATE", record)

    def test_invalid_record_is_rejected(self):
        adapter = GoogleDNSEcosystem(FakeGoogleDNSClient())
        record = DNSRecord("www.example.com", "INVALID", "x")
        with self.assertRaises(ValueError):
            adapter.apply_change("zone-1", "CREATE", record, approved=True)


if __name__ == "__main__":
    unittest.main()
