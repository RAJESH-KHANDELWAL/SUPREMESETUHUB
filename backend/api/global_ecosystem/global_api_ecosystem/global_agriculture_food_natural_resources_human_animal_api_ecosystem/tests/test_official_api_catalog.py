import unittest
from pathlib import Path
from ..catalog import list_api_providers, get_api_provider, list_api_families, get_api_family
from ..manager import get_manager

class AgricultureApiCatalogTests(unittest.TestCase):
    def test_source_linked_unique_providers(self):
        items = list_api_providers()
        slugs = [x["slug"] for x in items]
        self.assertGreaterEqual(len(items), 6)
        self.assertEqual(len(slugs), len(set(slugs)))
        self.assertTrue(all(x["docs"].startswith("https://") for x in items))
    def test_provider_and_family_lookup(self):
        self.assertEqual(get_api_provider("FAOSTAT")["slug"], "faostat")
        self.assertEqual(get_api_family("nasa-power", "daily-point-and-regional")["provider_slug"], "nasa_power")
        self.assertIsNone(get_api_family("unknown", "unknown"))
    def test_family_keys_unique(self):
        items = list_api_families()
        keys = [(x["provider_slug"], x["family_slug"]) for x in items]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertGreaterEqual(len(items), 30)
    def test_no_runtime_claim(self):
        status = get_manager().status()
        self.assertFalse(status["live_connection_verified"])
        self.assertFalse(status["requests_enabled"])
    def test_provider_package_contract(self):
        root = Path(__file__).resolve().parents[1]
        for item in list_api_providers():
            folder = root / (item["slug"] + "_api_ecosystem")
            for name in ("__init__.py", "README.md", "manager.py", "manager.php", "service.py"):
                self.assertTrue((folder / name).is_file(), str(folder / name))

if __name__ == "__main__":
    unittest.main()
