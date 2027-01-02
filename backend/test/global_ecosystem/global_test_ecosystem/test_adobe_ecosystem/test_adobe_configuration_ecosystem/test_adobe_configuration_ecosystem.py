"""Offline checks for Adobe configuration."""

if __name__ == "__main__":
    from pathlib import Path
    import subprocess
    import sys

    runner = Path(__file__).resolve().parents[1] / "test_adobe_ecosystem.py"
    raise SystemExit(subprocess.call([sys.executable, str(runner), "configuration", *sys.argv[1:]]))

from backend.config.global_ecosystem.global_config_ecosystem.adobe_config_ecosystem.manager import missing_settings


def test_missing_settings():
    assert missing_settings({}) == ("ADOBE_CLIENT_ID", "ADOBE_CLIENT_SECRET")
    config = {"ADOBE_CLIENT_ID": "client", "ADOBE_CLIENT_SECRET": " "}
    assert missing_settings(config) == ("ADOBE_CLIENT_SECRET",)
    config["ADOBE_CLIENT_SECRET"] = "sample"
    assert not missing_settings(config)


def test_provider_matches_configuration(monkeypatch):
    from backend.integration.provider.adobe import AdobeProvider

    monkeypatch.setenv("ADOBE_CLIENT_ID", "example")
    for secret in ("", " ", "example"):
        monkeypatch.setenv("ADOBE_CLIENT_SECRET", secret)
        expected = "NEEDS_CONFIGURATION" if missing_settings() else "CONFIGURED_NOT_VERIFIED"
        assert AdobeProvider().health()["status"] == expected
