"""Offline checks for Adobe provider_governance_core."""

if __name__ == "__main__":
    from pathlib import Path
    import subprocess
    import sys

    runner = Path(__file__).resolve().parents[2] / "test_adobe_ecosystem.py"
    raise SystemExit(subprocess.call([sys.executable, str(runner), "provider_governance_core", *sys.argv[1:]]))

from backend.integration.global_ecosystem.global_integration_ecosystem.adobe_integration_ecosystem.manager import get_provider
from backend.core.global_ecosystem.global_core_ecosystem.adobe_core_ecosystem.adobe_provider_governance_core_ecosystem import get_manager


def test_credentials_do_not_grant_access(monkeypatch):
    monkeypatch.setenv("ADOBE_CLIENT_ID", "example")
    monkeypatch.setenv("ADOBE_CLIENT_SECRET", "sample")
    assert get_provider().health()["live_connection_verified"] is False
    governance = get_manager().status()
    assert governance["domain_id"] == "PROVIDER_GOVERNANCE"
    assert governance["live_connections_verified"] == governance["api_calls_performed"] == 0
