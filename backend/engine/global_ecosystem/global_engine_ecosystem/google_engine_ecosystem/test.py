"""Root-level offline smoke tests for the Google ENGINE manager contract."""
import unittest

from .manager import EcosystemEngineManager


class GoogleEngineManagerSmokeTest(unittest.TestCase):
    def test_engine_status_identifies_layer(self):
        result = EcosystemEngineManager().status()
        self.assertEqual(result["layer"], "ENGINE")
        self.assertEqual(result["ecosystem"], "GOOGLE ENGINE ECOSYSTEM")
        self.assertFalse(result["live_connection_verified"])
        self.assertEqual(result["remote_workloads_executed"], 0)


if __name__ == "__main__":
    unittest.main()
