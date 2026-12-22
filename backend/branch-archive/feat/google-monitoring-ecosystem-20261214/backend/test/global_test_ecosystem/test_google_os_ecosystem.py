"""Regression tests for the Google OS catalog boundary."""
import unittest

from backend.os.global_ecosystem.global_os_ecosystem.google_os_ecosystem import get_manager


class GoogleOSEcosystemTests(unittest.TestCase):
    def test_health_is_offline_and_safe(self):
        report = get_manager().health()
        self.assertTrue(report["healthy"])
        self.assertFalse(report["host_os_detected"])
        self.assertTrue(all(report["checks"].values()))

    def test_validates_google_os_metadata(self):
        record = get_manager().validate_record({
            "family": "android",
            "name": "Android",
        })
        self.assertEqual(record["family"], "android")
        self.assertFalse(record["host_os_detected"])

    def test_rejects_unknown_family(self):
        with self.assertRaises(ValueError):
            get_manager().validate_record({"family": "unknown", "name": "OS"})


if __name__ == "__main__":
    unittest.main()
