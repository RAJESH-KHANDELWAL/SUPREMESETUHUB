"""Fresh Python tests for Backend Global Foundation Ecosystem."""
import unittest
from pathlib import Path
from backend.foundation.global_ecosystem.manager import get_manager as get_global_manager
from backend.foundation.global_ecosystem.global_foundation_ecosystem import GlobalFoundationEcosystemManager, get_manager

EXPECTED_DOMAIN_COUNT = 22


class BackendGlobalFoundationEcosystemTests(unittest.TestCase):
    def test_global_ecosystem_resolves_foundation_manager(self):
        self.assertIsInstance(get_global_manager().get_global_foundation_manager(), GlobalFoundationEcosystemManager)
    def test_global_foundation_manager_health(self):
        report=get_manager().health()
        self.assertTrue(report["healthy"],report)
        self.assertEqual(report["name"],"BACKEND GLOBAL FOUNDATION ECOSYSTEM")
        self.assertEqual(report["expected_domain_count"], EXPECTED_DOMAIN_COUNT)
        self.assertEqual(report["present_domain_count"], EXPECTED_DOMAIN_COUNT)
        self.assertEqual(report["implementation_status"],"MIXED_INTEGRATION_AND_SCAFFOLD")
        self.assertFalse(report["provider_operations_enabled"])
    def test_global_foundation_php_bridge_exists(self):
        package=next(p / "backend/foundation" for p in Path(__file__).resolve().parents if (p / "backend/foundation/manager.py").is_file())/"global_ecosystem"/"global_foundation_ecosystem"
        self.assertTrue((package/"manager.php").is_file())


def test_manager_contract():
    report = get_manager().health()
    assert report["name"] == "BACKEND GLOBAL FOUNDATION ECOSYSTEM"
    assert isinstance(report.get("checks"), dict)
    assert report["expected_domain_count"] == EXPECTED_DOMAIN_COUNT
    assert report["present_domain_count"] == EXPECTED_DOMAIN_COUNT
    assert report["provider_operations_enabled"] is False

from backend.test.test_frontend_global_foundation_ecosystem import FrontendGlobalFoundationEcosystemTests
