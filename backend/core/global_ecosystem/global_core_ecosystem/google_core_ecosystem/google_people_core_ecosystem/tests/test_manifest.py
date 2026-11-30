"""Contract tests for Google People Core metadata."""
import json
from pathlib import Path

from ..ecosystem_config import API_NAME, AVAILABILITY, LIVE_CONNECTION_ENABLED, PRODUCT_ID, PRODUCT_NAME
from ..schemas.product_schema import validate


def test_people_core_manifest_matches_canonical_product():
    package = Path(__file__).resolve().parents[1]
    manifest = json.loads((package / "ecosystem_manifest.json").read_text(encoding="utf-8"))
    assert validate(manifest)
    assert manifest["product_id"] == PRODUCT_ID == "contacts"
    assert manifest["product_name"] == PRODUCT_NAME == "Google Contacts"
    assert manifest["api"] == API_NAME == "People API"
    assert manifest["availability"] == AVAILABILITY
    assert LIVE_CONNECTION_ENABLED is False
