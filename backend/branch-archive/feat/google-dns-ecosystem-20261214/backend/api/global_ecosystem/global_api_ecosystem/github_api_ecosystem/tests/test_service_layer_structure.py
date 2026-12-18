import importlib
import unittest
from pathlib import Path
from ..official_api_catalog import list_official_api_surfaces

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = __package__.rsplit(".tests", 1)[0]

class GitHubApiServiceStructureTests(unittest.TestCase):
    def test_every_official_api_family_has_manager_php_python_and_service(self):
        for item in list_official_api_surfaces():
            package = ROOT / f"github_{item['slug']}_api_ecosystem"
            for filename in ("__init__.py", "README.md", "manager.py", "manager.php", "service.py"):
                with self.subTest(api_family=item["slug"], file=filename):
                    self.assertTrue((package / filename).is_file())

    def test_api_family_managers_delegate_and_run_status(self):
        for item in list_official_api_surfaces():
            package = ROOT / f"github_{item['slug']}_api_ecosystem"
            source = (package / "manager.py").read_text(encoding="utf-8")
            with self.subTest(api_family=item["slug"]):
                self.assertIn("from .service import get_service", source)
                manager = importlib.import_module(f"{PACKAGE}.{package.name}.manager").get_manager()
                self.assertIsInstance(manager.status(), dict)

if __name__ == "__main__":
    unittest.main()
