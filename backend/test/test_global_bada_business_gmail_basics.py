"""Tests for GMAIL BASICS in the existing Bada Business CORE and API ecosystems."""
import unittest

from backend.core.global_ecosystem.global_core_ecosystem.bada_business_core_ecosystem.community_49_gmail_basics import get_manager as get_core_manager
from backend.api.global_ecosystem.global_api_ecosystem.bada_business_api_ecosystem.community_49_gmail_basics import get_manager as get_api_manager


class BadaBusinessGmailBasicsTests(unittest.TestCase):
    def test_core_reads_canonical_course_link(self):
        manager = get_core_manager()
        course = manager.get_course()
        self.assertIsNotNone(course)
        self.assertEqual(course["id"], "community_49_gmail_basics")
        self.assertEqual(course["url"], "https://badabusinesscommunity.akamai.net.in/new-courses/49")
        self.assertTrue(manager.status()["success"])

    def test_api_catalogue_matches_course_and_does_not_call_remote_api(self):
        core = get_core_manager()
        api = get_api_manager()
        self.assertEqual(api.get_course(), core.get_course())
        status = api.status()
        self.assertTrue(status["success"])
        self.assertEqual(status["api_status"], "NOT_VERIFIED")
        self.assertEqual(status["api_calls_performed"], 0)


if __name__ == "__main__":
    unittest.main()
