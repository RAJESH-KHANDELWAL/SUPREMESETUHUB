"""Python tests for the Backend Foundation root."""
import unittest
from pathlib import Path

from backend.foundation.manager import get_manager


class BackendFoundationTests(unittest.TestCase):
    def test_foundation_manager_health(self):
        report = get_manager().health()
        self.assertTrue(report["healthy"], report)
        self.assertEqual(report["name"], "BACKEND FOUNDATION")
        self.assertEqual(
            set(report["checks"]),
            {"__init__.py", "manager.py", "manager.php", "global_ecosystem"},
        )

    def test_foundation_resolves_global_ecosystem_manager(self):
        manager = get_manager().get_global_ecosystem_manager()
        self.assertEqual(manager.NAME, "BACKEND GLOBAL ECOSYSTEM")
        self.assertTrue(manager.health()["healthy"])

    def test_foundation_php_bridge_exists(self):
        root = next(p / "backend/foundation" for p in Path(__file__).resolve().parents if (p / "backend/foundation/manager.py").is_file())
        self.assertTrue((root / "manager.php").is_file())


def test_manager_contract():
    report = get_manager().health()
    assert report["name"] == "BACKEND FOUNDATION"
    assert isinstance(report.get("checks"), dict)
    assert report["healthy"] is True


if __name__ == "__main__":
    unittest.main()
