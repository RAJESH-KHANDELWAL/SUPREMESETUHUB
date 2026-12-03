"""Manifest consistency checks for individual adult performer rights consent."""
import json
from pathlib import Path


def test_manifest_matches_module():
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / "ecosystem_manifest.json").read_text(encoding="utf-8"))
    assert manifest["module_id"] == "individual_adult_performer_rights_consent"
    assert manifest["api_module_id"] == "individual_adult_performer_rights_consent_api_ecosystem"
    assert manifest["core_module_id"] == "individual_adult_performer_rights_consent_core_ecosystem"
    assert manifest["external_integrations_enabled"] is False
