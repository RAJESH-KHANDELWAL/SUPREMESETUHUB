"""Tests for the repository-defined canonical Google provider manifest."""
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[10]
MANIFEST = REPO_ROOT / "backend" / "global_ecosystem" / "google_ecosystem" / "provider_manifest.json"


def test_provider_manifest_identifies_google_and_canonical_root():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    assert manifest["provider"]["id"] == "google"
    assert manifest["provider"]["canonical_root"] == "backend/global_ecosystem/google_ecosystem"


def test_provider_manifest_marks_architecture_as_repository_defined():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    assert manifest["architecture"]["status"] == "REPOSITORY_DEFINED_NOT_GOOGLE_PUBLISHED"
    assert manifest["layers"]
    assert [layer["order"] for layer in manifest["layers"]] == sorted(layer["order"] for layer in manifest["layers"])
