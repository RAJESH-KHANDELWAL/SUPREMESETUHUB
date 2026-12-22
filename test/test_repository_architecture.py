"""Repository-level contract tests for Root, Backend, and Frontend."""
import unittest

from foundation.manager import get_manager as foundation_manager
from infrastructure.manager import get_manager as infrastructure_manager
from continuous_integration.global_ecosystem.global_continuous_integration_ecosystem.ci_repository_architecture.ci_repository_architecture import (
    run as repository_layer_ci,
)


class RepositoryArchitectureTests(unittest.TestCase):
    def test_repository_foundation_contract(self):
        report = foundation_manager().health()
        self.assertTrue(report["healthy"], report)

    def test_repository_infrastructure_contract(self):
        report = infrastructure_manager().health()
        self.assertTrue(report["healthy"], report)

    def test_contract_has_three_independent_layers(self):
        report = foundation_manager().health()
        self.assertEqual(
            set(report["contract"]["layers"]),
            {"repository", "backend", "frontend"},
        )

    def test_root_backend_frontend_are_connected(self):
        report = repository_layer_ci()
        self.assertTrue(report["healthy"], report)


if __name__ == "__main__":
    unittest.main()
