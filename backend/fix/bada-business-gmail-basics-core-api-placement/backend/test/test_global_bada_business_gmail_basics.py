"""Parity tests for the GMAIL BASICS course packages in Bada Business CORE and API."""
import unittest

from backend.core.global_ecosystem.global_core_ecosystem.global_bada_business_core_ecosystem.community_49_gmail_basics import (
    get_course as get_core_course,
    status as core_status,
)
from backend.api.global_ecosystem.global_api_ecosystem.global_bada_business_api_ecosystem.community_49_gmail_basics import (
    get_course as get_api_course,
    status as api_status,
)


class GlobalBadaBusinessGmailBasicsTests(unittest.TestCase):
    def test_core_reads_canonical_course_link(self):
        course = get_core_course()
        self.assertIsNotNone(course)
        self.assertEqual(course["id"], "community_49_gmail_basics")
        self.assertEqual(course["url"], "https://badabusinesscommunity.akamai.net.in/new-courses/49")
        self.assertTrue(core_status()["success"])

    def test_api_delegates_to_core_and_does_not_call_remote_api(self):
        self.assertEqual(get_api_course(), get_core_course())
        status = api_status()
        self.assertTrue(status["success"])
        self.assertEqual(status["data_owner"], "GLOBAL_BADA_BUSINESS_CORE_ECOSYSTEM")
        self.assertEqual(status["api_status"], "NOT_VERIFIED")
        self.assertEqual(status["api_calls_performed"], 0)


if __name__ == "__main__":
    unittest.main()
