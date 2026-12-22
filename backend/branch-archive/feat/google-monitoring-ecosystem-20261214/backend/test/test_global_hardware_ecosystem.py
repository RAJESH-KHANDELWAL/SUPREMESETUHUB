"""Regression tests for the offline-first global hardware taxonomy."""
import unittest

from backend.hardware.global_ecosystem.global_hardware_ecosystem import get_manager


class GlobalHardwareEcosystemTests(unittest.TestCase):
    def test_health_is_offline_and_does_not_claim_device_presence(self):
        report = get_manager().health()
        self.assertTrue(report["healthy"])
        self.assertFalse(report["device_presence_verified"])
        self.assertTrue(report["checks"]["no_device_probe"])

    def test_validates_hardware_metadata(self):
        record = get_manager().validate_record({
            "category": "gpu_accelerator",
            "name": "Example accelerator",
            "manufacturer": "Example vendor",
        })
        self.assertEqual(record["category"], "gpu_accelerator")
        self.assertFalse(record["device_presence_verified"])

    def test_rejects_unknown_category(self):
        with self.assertRaises(ValueError):
            get_manager().validate_record({"category": "unknown", "name": "Device"})


if __name__ == "__main__":
    unittest.main()
