"""Tests for the read-only Google API Discovery client."""
import json
from unittest.mock import patch

from backend.api.global_ecosystem.global_api_ecosystem.google.google_api_services.google_api_ecosystem.google.api_discovery import (
    GoogleAPIDiscoveryService,
)


class _Response:
    def __init__(self, payload):
        self.payload = payload

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return False

    def read(self):
        return json.dumps(self.payload).encode("utf-8")


def test_discovery_directory_normalizes_all_api_version_entries():
    payload = {
        "discoveryVersion": "v1",
        "items": [{
            "id": "drive:v3",
            "name": "drive",
            "version": "v3",
            "title": "Google Drive API",
            "description": "Manage Drive files",
            "discoveryRestUrl": "https://www.googleapis.com/discovery/v1/apis/drive/v3/rest",
            "documentationLink": "https://developers.google.com/drive/api",
            "preferred": True,
            "labels": ["REST"],
        }],
    }
    with patch(
        "backend.api.global_ecosystem.global_api_ecosystem.google.google_api_services.google_api_ecosystem.google.api_discovery.urlopen",
        return_value=_Response(payload),
    ):
        result = GoogleAPIDiscoveryService().list_apis()
    assert result["api_count"] == 1
    assert result["apis"][0]["id"] == "drive:v3"
    assert result["apis"][0]["discovery_rest_url"].startswith("https://")


def test_discovery_document_rejects_non_google_hosts():
    service = GoogleAPIDiscoveryService()
    try:
        service.get_discovery_document("https://example.com/steal")
    except ValueError as exc:
        assert "GOOGLE_HTTPS_HOST" in str(exc)
    else:
        raise AssertionError("non-Google discovery URL must be rejected")


def test_product_api_manager_returns_reviewable_candidates_not_automatic_mapping():
    from unittest.mock import patch
    from backend.api.global_ecosystem.global_api_ecosystem.google.google_api_services.google_api_ecosystem.google.api_runtime import (
        GoogleAPIOfferingManager,
    )

    directory = {
        "success": True,
        "source": "https://discovery.googleapis.com/discovery/v1/apis",
        "coverage_scope": "test discovery directory",
        "api_count": 1,
        "apis": [{
            "id": "drive:v3", "name": "drive", "version": "v3",
            "title": "Google Drive API", "description": "Manage Drive files",
            "preferred": True,
        }],
    }
    with patch(
        "backend.api.global_ecosystem.global_api_ecosystem.google.google_api_services.google_api_ecosystem.google.api_runtime.GoogleAPIDiscoveryService.list_apis",
        return_value=directory,
    ):
        result = GoogleAPIOfferingManager("drive").discover_api_candidates()
    assert result["candidate_count"] == 1
    assert result["candidates"][0]["id"] == "drive:v3"
    assert result["automatic_mapping"] is False
    assert result["review_required"] is True
