"""Offline checks for Adobe monitoring."""

if __name__ == "__main__":
    from pathlib import Path
    import subprocess
    import sys

    runner = Path(__file__).resolve().parents[1] / "test_adobe_ecosystem.py"
    raise SystemExit(subprocess.call([sys.executable, str(runner), "monitoring", *sys.argv[1:]]))

from backend.monitoring.global_ecosystem.global_monitoring_ecosystem.adobe_monitoring_ecosystem.manager import snapshot


def test_snapshot_is_redacted(monkeypatch):
    monkeypatch.setenv("ADOBE_CLIENT_ID", "fake-client")
    monkeypatch.setenv("ADOBE_CLIENT_SECRET", "fake-secret")
    assert snapshot() == {
        "configuration": "CONFIGURED_NOT_VERIFIED", "connection": "NOT_TESTED",
        "families": 10, "verified_connections": 0,
    }
