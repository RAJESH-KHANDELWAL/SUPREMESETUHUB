"""Regression tests for the Google network service catalog."""
import unittest

from backend.network.global_ecosystem.global_network_ecosystem.google_network_ecosystem import get_manager


class GoogleNetworkEcosystemTests(unittest.TestCase):
    def test_health_does_not_claim_live_connection(self):
        report = get_manager().health()
        self.assertTrue(report["healthy"])
        self.assertFalse(report["live_google_connection_verified"])
        self.assertTrue(all(report["checks"].values()))

    def test_validates_google_cloud_network_service(self):
        record = get_manager().validate_record({"service": "cloud_vpc", "name": "Example VPC"})
        self.assertEqual(record["service"], "cloud_vpc")
        self.assertFalse(record["live_google_connection_verified"])

    def test_rejects_unknown_service(self):
        with self.assertRaises(ValueError):
            get_manager().validate_record({"service": "unknown", "name": "Example"})


if __name__ == "__main__":
    unittest.main()
