"""Python tests for the Backend Foundation root."""
import unittest
from pathlib import Path

from backend.foundation.manager import get_manager


class BackendFoundationTests(unittest.TestCase):
    def test_foundation_manager_health(self):
        report = get_manager().health()
        self.assertTrue(report["healthy"], report)
        self.assertEqual(report["name"], "BACKEND FOUNDATION")
        expected = {
            "foundation_package", "foundation_manager_python", "foundation_manager_php",
            "architecture_contract", "architecture_contract_valid", "global_ecosystem",
            "work_modes_and_client_boundaries_policy_valid",
            "adult_personal_freedom_policy_valid", "work_assignment_policy_valid",
        }
        for manager in ("global_ecosystem", "global_foundation_ecosystem",
                        "root_foundation", "frontend_foundation"):
            expected.update(f"{manager}_manager_{lang}" for lang in ("python", "php"))
        layers = ("root", "backend", "frontend")
        for source in layers:
            for target in layers:
                if source != target:
                    direction = f"{source}_foundation_to_{target}_foundation_connected"
                    expected.update(f"{direction}_{part}" for part in ("folder", "python", "php"))
        self.assertEqual(set(report["checks"]), expected)
        self.assertTrue(all(report["checks"].values()), report["checks"])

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
