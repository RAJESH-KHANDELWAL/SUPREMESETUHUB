"""Contract checks for the Backend Global WiFi CI entry point."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[6]
CI_DIR = ROOT / "backend" / "continuous_integration" / "global_ecosystem" / "ci_backend_global_wifi_ecosystem"
CANONICAL = ROOT / "backend" / "continuous_integration" / "global_ecosystem" / "global_continuous_integration_ecosystem" / "ci_wifi_ecosystem"

class BackendGlobalWiFiCITests(unittest.TestCase):
    def test_backend_global_wifi_python_entrypoint_exists(self):
        self.assertTrue((CI_DIR / "ci_backend_global_wifi_ecosystem.py").is_file())

    def test_backend_global_wifi_php_entrypoint_exists(self):
        self.assertTrue((CI_DIR / "ci_backend_global_wifi_ecosystem.php").is_file())

    def test_canonical_wifi_python_and_php_runners_exist(self):
        self.assertTrue((CANONICAL / "ci_wifi_ecosystem.py").is_file())
        self.assertTrue((CANONICAL / "ci_wifi_ecosystem.php").is_file())

if __name__ == "__main__":
    unittest.main()
