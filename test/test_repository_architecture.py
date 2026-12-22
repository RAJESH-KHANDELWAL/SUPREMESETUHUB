"""Repository-level tests for all three connected architecture layers."""
import unittest
from foundation.manager import get_manager as foundation_manager
from infrastructure.manager import get_manager as infrastructure_manager
from backend.continuous_integration.ci_layer_connections import run as backend_ci
from frontend.continuous_integration.ci_layer_connections import run as frontend_ci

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

    def test_backend_layer_connections(self):
        report = backend_ci()
        self.assertTrue(report["healthy"], report)

    def test_frontend_layer_connections(self):
        report = frontend_ci()
        self.assertTrue(report["healthy"], report)

if __name__ == "__main__":
    unittest.main()
