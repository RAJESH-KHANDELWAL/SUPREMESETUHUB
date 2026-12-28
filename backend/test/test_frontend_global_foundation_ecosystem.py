"""Frontend-side tests for Foundation and Infrastructure ecosystem connectors."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import shutil
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[2]
FOUNDATION = ROOT / "frontend" / "foundation"
GLOBAL_ECOSYSTEM = FOUNDATION / "global_ecosystem"
PACKAGE = GLOBAL_ECOSYSTEM / "global_foundation_ecosystem"


BACKEND_INFRASTRUCTURE = ROOT / "backend/infrastructure"
GLOBAL_INFRASTRUCTURE = BACKEND_INFRASTRUCTURE / "global_ecosystem/global_infrastructure_ecosystem"
FOUNDATION_CONNECTOR = ROOT / "backend/foundation/frontend_foundation_to_backend_foundation_connected/frontend_foundation_to_backend_foundation_connected"


def load_module(path, name):
    spec = spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load module: {path}")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class FrontendGlobalFoundationEcosystemTests(unittest.TestCase):
    def test_frontend_parent_manager_health(self):
        report = load_module(GLOBAL_ECOSYSTEM / "manager.py", "frontend_global_ecosystem_manager").get_manager().health()
        self.assertTrue(report["healthy"], report)

    def test_frontend_foundation_manager_health(self):
        report = load_module(PACKAGE / "manager.py", "frontend_global_foundation_manager").get_manager().health()
        self.assertTrue(report["healthy"], report)

    def test_frontend_to_backend_foundation_connector(self):
        result = load_module(
            FOUNDATION_CONNECTOR.with_suffix(".py"), "frontend_foundation_connector"
        ).connect()
        self.assertEqual(result["direction"], "frontend_to_backend")
        self.assertTrue(result["connected"], result)
        self.assert_package_pair(PACKAGE, ROOT / "backend/foundation/global_ecosystem/global_foundation_ecosystem")

    def assert_package_pair(self, source, target):
        for package in (source, target):
            for filename in ("__init__.py", "manager.py", "manager.php"):
                self.assertTrue((package / filename).is_file(), str(package / filename))

    def test_frontend_foundation_and_backend_infrastructure_packages(self):
        self.assert_package_pair(PACKAGE, GLOBAL_INFRASTRUCTURE)

    def test_frontend_foundation_and_backend_infrastructure_roots(self):
        self.assert_package_pair(FOUNDATION, BACKEND_INFRASTRUCTURE)

    def test_frontend_global_infrastructure_to_backend_global_foundation_connector(self):
        connector = (
            ROOT / "frontend" / "infrastructure" / "global_ecosystem"
            / "global_infrastructure_ecosystem"
            / "frontend_global_infrastructure_ecosystem_backend_global_foundation_ecosystem_connect.py"
        )
        result = load_module(connector, "frontend_global_infrastructure_backend_foundation").connect_ecosystems()
        self.assertTrue(result["connected"], result)

    @unittest.skipUnless(shutil.which("php"), "PHP CLI is not installed")
    def test_frontend_php_files_pass_syntax_check(self):
        files = (
            FOUNDATION / "manager.php",
            BACKEND_INFRASTRUCTURE / "manager.php",
            GLOBAL_ECOSYSTEM / "manager.php",
            PACKAGE / "manager.php",
            FOUNDATION_CONNECTOR.with_suffix(".php"),
            GLOBAL_INFRASTRUCTURE / "manager.php",
            ROOT / "frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/frontend_global_infrastructure_ecosystem_backend_global_foundation_ecosystem_connect.php",
        )
        for path in files:
            result = subprocess.run(["php", "-l", str(path)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, f"{path}: {result.stdout}{result.stderr}")


if __name__ == "__main__":
    unittest.main()
