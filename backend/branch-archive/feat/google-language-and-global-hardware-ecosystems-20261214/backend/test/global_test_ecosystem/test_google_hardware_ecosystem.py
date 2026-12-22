"""Regression tests for the Google hardware catalog boundary."""
import unittest

from backend.hardware.global_ecosystem.global_hardware_ecosystem.google_hardware_ecosystem import get_manager


class GoogleHardwareEcosystemTests(unittest.TestCase):
    def test_health_is_offline_and_safe(self):
        report = get_manager().health()
        self.assertTrue(report["healthy"])
        self.assertFalse(report["device_presence_verified"])
        self.assertTrue(all(report["checks"].values()))

    def test_validates_google_hardware_metadata(self):
        record = get_manager().validate_record({
            "family": "pixel_phone",
            "name": "Example Pixel device",
        })
        self.assertEqual(record["family"], "pixel_phone")
        self.assertFalse(record["device_presence_verified"])

    def test_rejects_unknown_family(self):
        with self.assertRaises(ValueError):
            get_manager().validate_record({"family": "unknown", "name": "Device"})


if __name__ == "__main__":
    unittest.main()
