"""Regression checks for the retired Adobe provider API package."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[6]
API = ROOT / "backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem"

class AdobeProviderApiRetirementTests(unittest.TestCase):
    def test_retired_package_is_absent(self):
        self.assertFalse((API / "adobe_provider_api_ecosystem").exists())

    def test_main_api_managers_remain_available(self):
        self.assertTrue((API / "manager.py").is_file())
        self.assertTrue((API / "manager.php").is_file())

if __name__ == "__main__":
    unittest.main()
