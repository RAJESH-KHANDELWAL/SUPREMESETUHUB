"""Backend layer connection contract tests."""
import unittest
from backend.continuous_integration.ci_layer_connections import run

class BackendLayerConnectionTests(unittest.TestCase):
    def test_backend_foundation_and_infrastructure_connections(self):
        report = run()
        self.assertTrue(report["healthy"], report)

if __name__ == "__main__":
    unittest.main()
