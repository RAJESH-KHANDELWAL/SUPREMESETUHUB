"""Offline Adobe provider checks."""

from __future__ import annotations

if __name__ == "__main__":
    from pathlib import Path
    import subprocess
    import sys

    runner = Path(__file__).resolve().parents[1] / "test_adobe_ecosystem.py"
    raise SystemExit(subprocess.call([sys.executable, str(runner), "provider", *sys.argv[1:]]))

from pathlib import Path

import pytest

from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.manager import (
    get_manager,
)
from backend.core.global_ecosystem.global_core_ecosystem.adobe_core_ecosystem.adobe_provider_governance_core_ecosystem import (
    get_manager as governance_manager,
)
from backend.integration.provider import AdobeProvider


@pytest.mark.parametrize(
    "client, secret, expected",
    [
        ("", "", "NEEDS_CONFIGURATION"),
        ("test-client", " ", "NEEDS_CONFIGURATION"),
        ("test-client", "test-secret", "CONFIGURED_NOT_VERIFIED"),
    ],
)
def test_provider_configuration_is_separate_from_connection(monkeypatch, client, secret, expected):
    monkeypatch.setenv("ADOBE_CLIENT_ID", client)
    monkeypatch.setenv("ADOBE_CLIENT_SECRET", secret)
    provider = AdobeProvider()
    health = provider.health()
    assert health["provider"] == "ADOBE"
    assert health["status"] == expected
    assert health["connection"] == "NOT_TESTED"
    assert health["live_connection_verified"] is False
    assert "test-secret" not in str(health)
    assert (Path(__file__).resolve().parents[6] / provider.metadata()["setup_guide"]).is_file()


def test_provider_governance_keeps_entitlements_unverified():
    status = governance_manager().status()
    assert status["domain_id"] == "PROVIDER_GOVERNANCE"
    assert status["runtime_status"] == "DISCOVERY_ONLY"
    assert status["live_connections_verified"] == status["api_calls_performed"] == 0
    api = get_manager().status()
    assert api["family_count"] == api["entitlement_requirements_documented"] == 10
    assert api["account_entitlements_verified"] == api["live_api_connections_verified"] == 0
    assert api["authentication_configured"] is False
    assert api["api_calls_performed"] == 0


def test_global_api_catalog_points_to_adobe_provider_and_api():
    from backend.api.global_api_ecosystem_catalog import get_provider_ecosystem

    root = Path(__file__).resolve().parents[6]
    record = get_provider_ecosystem("Adobe")
    api = root / record["provider_api_ecosystem_path"]
    assert (api / "manager.py").is_file() and (api / "manager.php").is_file()
    assert api / "README.md" == root / AdobeProvider().metadata()["setup_guide"]
    assert record["code_path"] == "backend/integration/provider/adobe.py"
    assert (root / record["code_path"]).is_file()
    assert record["live_connection_verified"] is False
