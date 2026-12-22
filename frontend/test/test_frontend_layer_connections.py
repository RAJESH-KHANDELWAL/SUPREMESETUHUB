"""Frontend layer connection contract tests."""
import unittest
from frontend.continuous_integration.ci_layer_connections import run
class FrontendLayerConnectionTests(unittest.TestCase):
    def test_frontend_foundation_and_infrastructure_connections(self):
        report = run()
        self.assertTrue(report["healthy"], report)
if __name__ == "__main__":
    unittest.main()
