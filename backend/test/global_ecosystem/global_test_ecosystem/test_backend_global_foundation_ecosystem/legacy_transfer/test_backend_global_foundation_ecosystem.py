"""Legacy 14-domain Backend Global Foundation contract."""
import unittest
from pathlib import Path
from backend.foundation.global_ecosystem.manager import get_manager as get_global_manager
from backend.foundation.global_ecosystem.global_foundation_ecosystem import GlobalFoundationEcosystemManager, get_manager
from backend.test.test_frontend_global_foundation_ecosystem import FrontendGlobalFoundationEcosystemTests

class BackendGlobalFoundationEcosystemTests(unittest.TestCase):
    def test_global_ecosystem_resolves_foundation_manager(self):
        self.assertIsInstance(get_global_manager().get_global_foundation_manager(), GlobalFoundationEcosystemManager)
    def test_global_foundation_manager_health(self):
        report=get_manager().health()
        self.assertTrue(report["healthy"],report)
        self.assertEqual(report["name"],"BACKEND GLOBAL FOUNDATION ECOSYSTEM")
        self.assertEqual(report["expected_domain_count"],14)
        self.assertEqual(report["present_domain_count"],14)
        self.assertEqual(report["implementation_status"],"STRUCTURE_SCAFFOLD_ONLY")
        self.assertFalse(report["provider_operations_enabled"])
    def test_global_foundation_php_bridge_exists(self):
        package=Path(__file__).resolve().parents[5]/"foundation"/"global_ecosystem"/"global_foundation_ecosystem"
        self.assertTrue((package/"manager.php").is_file())

class TestBackendGlobalFoundation(BackendGlobalFoundationEcosystemTests):
    pass

class TestFrontendGlobalFoundation(FrontendGlobalFoundationEcosystemTests):
    pass

if __name__=="__main__": unittest.main()
