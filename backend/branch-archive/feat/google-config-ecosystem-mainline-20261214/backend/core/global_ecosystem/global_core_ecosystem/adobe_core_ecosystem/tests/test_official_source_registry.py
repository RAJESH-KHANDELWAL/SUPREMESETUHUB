import unittest

from ..official_source_registry import is_allowed_official_url, validate_source_registry


class AdobeOfficialSourceRegistryTests(unittest.TestCase):
    def test_registry_is_valid(self):
        self.assertEqual(validate_source_registry(), [])

    def test_accepts_first_party_adobe_https(self):
        self.assertTrue(is_allowed_official_url("https://developer.adobe.com/"))

    def test_rejects_github_as_authority(self):
        self.assertFalse(is_allowed_official_url("https://github.com/adobe/"))

    def test_rejects_non_https_and_lookalike_hosts(self):
        self.assertFalse(is_allowed_official_url("http://developer.adobe.com/"))
        self.assertFalse(is_allowed_official_url("https://developer.adobe.com.example.net/"))


if __name__ == "__main__":
    unittest.main()
