import unittest

from .manager import GoogleConfigManager
from .service import GoogleConfigService


class GoogleConfigTests(unittest.TestCase):
    def test_safe_defaults_disable_integration(self):
        result = GoogleConfigManager(GoogleConfigService(environ={})).initialize()
        self.assertFalse(result["values"]["enabled"])
        self.assertEqual(result["namespace"], "google")
        self.assertTrue(result["valid"])

    def test_environment_overrides_are_parsed(self):
        service = GoogleConfigService(environ={
            "GOOGLE_ENABLED": "true",
            "GOOGLE_PROJECT_ID": "sample-project-123",
            "GOOGLE_MAX_RETRIES": "5",
        })
        result = service.snapshot()
        self.assertTrue(result["values"]["enabled"])
        self.assertEqual(result["values"]["max_retries"], 5)
        self.assertTrue(result["valid"])

    def test_invalid_timeout_is_rejected(self):
        service = GoogleConfigService(overrides={"request_timeout_seconds": 999}, environ={})
        self.assertFalse(service.snapshot()["valid"])

    def test_invalid_project_id_is_rejected(self):
        service = GoogleConfigService(overrides={"project_id": "INVALID PROJECT"}, environ={})
        self.assertFalse(service.snapshot()["valid"])

    def test_secret_values_are_redacted(self):
        service = GoogleConfigService(overrides={"GOOGLE_API_KEY": "must-not-leak"}, environ={})
        self.assertEqual(service.snapshot()["values"]["GOOGLE_API_KEY"], "[REDACTED]")


if __name__ == "__main__":
    unittest.main()
