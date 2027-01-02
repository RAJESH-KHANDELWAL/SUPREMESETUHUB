"""Offline checks for Adobe cloud."""

if __name__ == "__main__":
    from pathlib import Path
    import subprocess
    import sys

    runner = Path(__file__).resolve().parents[1] / "test_adobe_ecosystem.py"
    raise SystemExit(subprocess.call([sys.executable, str(runner), "cloud", *sys.argv[1:]]))

from backend.cloud.global_ecosystem.global_cloud_ecosystem.adobe_cloud_ecosystem.manager import asset_operations


def test_assets_match_catalog():
    from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.manager import get_manager
    assets = next(x for x in get_manager().list_families()
                  if x["folder"] == "adobe_creative_cloud_assets_api_ecosystem")
    assert asset_operations()
    assert list(asset_operations()) == assets["endpoint_catalog"]
    assert assets["entitlement_requirements"]["access_gate"]
