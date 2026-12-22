"""Root-level smoke tests for the Google Engine manager contract."""
import unittest

from .manager import EcosystemEngineManager


class GoogleEngineManagerSmokeTest(unittest.TestCase):
    def test_engine_status_identifies_layer(self):
        result = EcosystemEngineManager().status()
        self.assertEqual(result["layer"], "ENGINE")
        self.assertEqual(result["ecosystem"], "GOOGLE ENGINE ECOSYSTEM")


if __name__ == "__main__":
    unittest.main()
