import unittest
from manager import get_metadata, get_status

class ManagerTests(unittest.TestCase):
    def test_metadata_identity(self):
        data = get_metadata()
        self.assertEqual(data["canonical_candidate_id"], "google-play-services:play-services-oss-licenses")
        self.assertEqual(data["maven_coordinate"], "com.google.android.gms:play-services-oss-licenses:17.5.3")
    def test_manager_is_metadata_only(self):
        status = get_status()
        self.assertFalse(status["connected"])
        self.assertFalse(status["execution_enabled"])

if __name__ == "__main__":
    unittest.main()
