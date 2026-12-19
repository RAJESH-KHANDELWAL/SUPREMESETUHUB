from pathlib import Path
import sys

PACKAGE_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PACKAGE_ROOT))

from catalog import CAPABILITIES, get_catalog


def test_wifi_catalog_has_unique_capabilities():
    assert CAPABILITIES
    assert len(CAPABILITIES) == len(set(CAPABILITIES))


def test_wifi_catalog_does_not_claim_live_integration():
    catalog = get_catalog()
    assert catalog["status"] == "architecture_scaffold"
    assert catalog["live_integration_verified"] is False
