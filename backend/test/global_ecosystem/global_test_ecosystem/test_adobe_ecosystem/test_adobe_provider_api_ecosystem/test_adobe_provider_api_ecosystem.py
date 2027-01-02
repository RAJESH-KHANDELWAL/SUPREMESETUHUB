"""Offline Adobe provider api checks."""

from __future__ import annotations

if __name__ == "__main__":
    from pathlib import Path
    import subprocess
    import sys

    runner = Path(__file__).resolve().parents[1] / "test_adobe_ecosystem.py"
    raise SystemExit(subprocess.call([sys.executable, str(runner), "provider_api", *sys.argv[1:]]))

import json
import unittest
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[6]
REGISTRY = (
    ROOT
    / "backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem"
    / "adobe_provider_api_ecosystem/official_sources.json"
)
REQUIRED_SOURCES = {
    "adobe_developer_api_catalog",
    "adobe_developer_console_api_services",
    "adobe_experience_platform_api_reference",
    "adobe_authentication_guide",
    "adobe_oauth_server_to_server",
    "adobe_user_oauth",
    "adobe_api_key_authentication",
    "adobe_developer_services_overview",
    "adobe_analytics_api_2_0",
}


class AdobeProviderApiRegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.data = json.loads(REGISTRY.read_text(encoding="utf-8"))

    def test_provider_classification(self) -> None:
        self.assertEqual(self.data["provider"], "Adobe")
        self.assertEqual(
            self.data["classification"],
            "adobe_owned_public_api_catalog_metadata_only",
        )

    def test_required_official_sources_are_present(self) -> None:
        sources = self.data["sources"]
        ids = {source["source_id"] for source in sources}
        self.assertTrue(REQUIRED_SOURCES.issubset(ids))
        self.assertGreaterEqual(len(sources), len(REQUIRED_SOURCES))

    def test_source_ids_are_unique(self) -> None:
        ids = [source["source_id"] for source in self.data["sources"]]
        self.assertTrue(all(isinstance(key, str) and key.strip() for key in ids))
        self.assertEqual(len(ids), len(set(ids)))

    def test_all_source_and_documentation_urls_are_https_adobe(self) -> None:
        for source in self.data["sources"]:
            self.assertEqual(source["owner"], "Adobe")
            self.assertTrue(source["scope"].strip())
            for field in ("url", "documentation_url"):
                parsed = urlparse(source[field])
                host = (parsed.hostname or "").lower()
                self.assertEqual(parsed.scheme, "https")
                self.assertTrue(
                    host == "adobe.com" or host.endswith(".adobe.com"),
                    source[field],
                )

    def test_authentication_references_are_canonical(self) -> None:
        by_id = {source["source_id"]: source for source in self.data["sources"]}
        self.assertEqual(
            by_id["adobe_api_key_authentication"]["url"],
            "https://developer.adobe.com/developer-console/docs/guides/authentication/APIKeyAuthentication/",
        )
        self.assertEqual(
            by_id["adobe_user_oauth"]["url"],
            "https://developer.adobe.com/developer-console/docs/guides/authentication/UserAuthentication/",
        )
        self.assertEqual(
            by_id["adobe_oauth_server_to_server"]["url"],
            "https://developer.adobe.com/developer-console/docs/guides/authentication/ServerToServerAuthentication/",
        )

    def test_scope_and_evidence_limits_are_explicit(self) -> None:
        rules = " ".join(self.data["evidence_rules"]).lower()
        scope = self.data["catalog_scope"].lower()
        self.assertIn("not a complete machine-readable inventory", rules)
        self.assertIn("not a complete machine-readable inventory", scope)
        self.assertIn("not proof of entitlement", rules)
        self.assertIn("live-tested connectivity", rules)

    def test_provider_manager_is_metadata_only(self) -> None:
        from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.adobe_provider_api_ecosystem import (
            AdobeProviderAPIManager,
        )

        manager = AdobeProviderAPIManager()
        status = manager.status()
        self.assertEqual(status["provider"], "Adobe")
        self.assertEqual(status["layer"], "API")
        self.assertEqual(status["data_policy"], "ADOBE_OFFICIAL_PUBLIC_DATA_ONLY")
        self.assertFalse(status["network_request_performed"])
        self.assertFalse(status["live_api_connection_verified"])
        self.assertEqual(len(manager.list_official_sources()), 9)
