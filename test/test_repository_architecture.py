"""Repository-level tests for Foundation and Infrastructure layer ownership."""
import unittest
from foundation.manager import get_manager as foundation_manager
from infrastructure.manager import get_manager as infrastructure_manager

class RepositoryArchitectureTests(unittest.TestCase):
    def test_repository_foundation_contract(self):
        report = foundation_manager().health()
        self.assertTrue(report["healthy"], report)

    def test_repository_infrastructure_contract(self):
        report = infrastructure_manager().health()
        self.assertTrue(report["healthy"], report)

    def test_contract_has_three_independent_layers(self):
        report = foundation_manager().health()
        self.assertEqual(set(report["contract"]["layers"]), {"repository", "backend", "frontend"})

if __name__ == "__main__":
    unittest.main()
