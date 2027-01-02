"""Offline checks for Adobe integration."""

if __name__ == "__main__":
    from pathlib import Path
    import subprocess
    import sys

    runner = Path(__file__).resolve().parents[1] / "test_adobe_ecosystem.py"
    raise SystemExit(subprocess.call([sys.executable, str(runner), "integration", *sys.argv[1:]]))

from backend.integration.global_ecosystem.global_integration_ecosystem.adobe_integration_ecosystem.manager import get_provider
from backend.integration.provider.adobe import AdobeProvider


def test_registered_provider():
    provider = get_provider()
    assert isinstance(provider, AdobeProvider)
    assert "ADOBE_PDF_SERVICES" in provider.metadata()["capabilities"]
    assert provider.health()["connection"] == "NOT_TESTED"
