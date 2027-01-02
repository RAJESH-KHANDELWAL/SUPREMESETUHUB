"""Offline checks for Adobe server."""

if __name__ == "__main__":
    from pathlib import Path
    import subprocess
    import sys

    runner = Path(__file__).resolve().parents[1] / "test_adobe_ecosystem.py"
    raise SystemExit(subprocess.call([sys.executable, str(runner), "server", *sys.argv[1:]]))

import pytest

from backend.server.global_ecosystem.global_server_ecosystem.adobe_server_ecosystem.manager import routes


def test_pdf_routes():
    assert ("POST", "/assets") in routes("adobe_pdf_services_api_ecosystem")
    with pytest.raises(KeyError):
        routes("unknown")
