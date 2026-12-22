"""Root-level smoke tests for the Google Core manager contract."""
import unittest

from .manager import GoogleCoreManager


class GoogleCoreManagerSmokeTest(unittest.TestCase):
    def test_manager_exposes_core_status(self):
        result = GoogleCoreManager().status()
        self.assertIsInstance(result, dict)
        self.assertTrue(result)

    def test_manager_exposes_provider_work_map(self):
        result = GoogleCoreManager().provider_work_map()
        self.assertIsInstance(result, dict)


if __name__ == "__main__":
    unittest.main()
