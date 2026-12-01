import importlib
import unittest
from pathlib import Path
from ..official_product_catalog import list_official_products
from ..catalog import list_github_families

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = __package__.rsplit(".tests", 1)[0]

class GitHubCoreServiceStructureTests(unittest.TestCase):
    def test_every_official_product_has_manager_php_python_and_service(self):
        for item in list_official_products():
            package = ROOT / f"github_{item['slug']}_core_ecosystem"
            for filename in ("__init__.py", "README.md", "manager.py", "manager.php", "service.py"):
                with self.subTest(product=item["slug"], file=filename):
                    self.assertTrue((package / filename).is_file())

    def test_product_managers_delegate_and_run_status(self):
        for item in list_official_products():
            package = ROOT / f"github_{item['slug']}_core_ecosystem"
            source = (package / "manager.py").read_text(encoding="utf-8")
            with self.subTest(product=item["slug"]):
                self.assertIn("from .service import", source)
                manager = importlib.import_module(f"{PACKAGE}.{package.name}.manager").get_manager()
                self.assertIsInstance(manager.status(), dict)

    def test_every_core_api_family_has_manager_php_python_and_service(self):
        for item in list_github_families():
            package = ROOT / f"github_{item['family']}_core_ecosystem"
            for filename in ("__init__.py", "README.md", "manager.py", "manager.php", "service.py"):
                with self.subTest(family=item["family"], file=filename):
                    self.assertTrue((package / filename).is_file())
            source = (package / "manager.py").read_text(encoding="utf-8")
            with self.subTest(family=item["family"]):
                self.assertIn("from .service import", source)
                manager = importlib.import_module(f"{PACKAGE}.{package.name}.manager").get_manager()
                self.assertIsInstance(manager.status(), dict)

if __name__ == "__main__":
    unittest.main()
