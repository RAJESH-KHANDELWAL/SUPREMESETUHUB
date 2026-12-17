"""Regression tests for the global network metadata catalog."""
import unittest

from backend.network.global_ecosystem.global_network_ecosystem import get_manager


class GlobalNetworkEcosystemTests(unittest.TestCase):
    def test_health_is_offline_and_safe(self):
        report = get_manager().health()
        self.assertTrue(report["healthy"])
        self.assertFalse(report["connectivity_verified"])
        self.assertTrue(all(report["checks"].values()))

    def test_accepts_wifi_and_internet_categories(self):
        manager = get_manager()
        for category in ("wifi_wireless", "internet_connectivity"):
            self.assertEqual(manager.validate_record({"category": category, "name": "Example"})["category"], category)

    def test_rejects_unknown_category(self):
        with self.assertRaises(ValueError):
            get_manager().validate_record({"category": "unknown", "name": "Example"})


if __name__ == "__main__":
    unittest.main()
