"""Offline tests for Adobe PDF Services-specific authentication and headers."""
import json
import unittest
from io import BytesIO
from urllib.parse import parse_qs

from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.adobe_pdf_services_api_ecosystem.auth import (
    AdobePdfServicesTokenProvider,
    PDF_SERVICES_TOKEN_URL,
)
from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.adobe_pdf_services_api_ecosystem.client import PdfServicesClient


class _Response:
    def __init__(self, payload):
        self.payload = json.dumps(payload).encode("utf-8")
        self.headers = {"Content-Type": "application/json"}

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self):
        return self.payload


class _Provider:
    def get_access_token(self):
        return "mock-pdf-token"


class _Opener:
    def __init__(self):
        self.calls = []

    def __call__(self, request, timeout):
        self.calls.append((request, timeout))
        return _Response({"access_token": "pdf-token", "token_type": "bearer", "expires_in": 3600})


class _ApiOpener:
    def __init__(self):
        self.request = None

    def open(self, request, timeout):
        self.request = request
        return _Response({"ok": True})


class PdfServicesAuthTests(unittest.TestCase):
    def test_uses_pdf_services_token_endpoint_and_form_fields_without_ims_scope(self):
        opener = _Opener()
        provider = AdobePdfServicesTokenProvider(
            client_id="client-id",
            client_secret="client-secret",
            opener=opener,
            clock=lambda: 100.0,
            expiry_skew_seconds=0,
        )
        self.assertEqual(provider.get_access_token(), "pdf-token")
        request, timeout = opener.calls[0]
        self.assertEqual(request.full_url, PDF_SERVICES_TOKEN_URL)
        fields = parse_qs(request.data.decode("ascii"))
        self.assertEqual(fields["client_id"], ["client-id"])
        self.assertEqual(fields["client_secret"], ["client-secret"])
        self.assertNotIn("scope", fields)
        self.assertEqual(timeout, 15.0)

    def test_caches_token_until_expiry(self):
        opener = _Opener()
        now = [100.0]
        provider = AdobePdfServicesTokenProvider(
            client_id="client-id",
            client_secret="client-secret",
            opener=opener,
            clock=lambda: now[0],
            expiry_skew_seconds=0,
        )
        self.assertEqual(provider.get_access_token(), "pdf-token")
        self.assertEqual(provider.get_access_token(), "pdf-token")
        self.assertEqual(len(opener.calls), 1)

    def test_client_adds_required_x_api_key(self):
        client = PdfServicesClient(
            base_url="https://pdf-services.adobe.io",
            token_provider=_Provider(),
            client_id="client-id",
        )
        opener = _ApiOpener()
        client._opener = opener
        self.assertEqual(client.request("GET", "assets"), {"ok": True})
        self.assertEqual(opener.request.get_header("X-api-key"), "client-id")
        self.assertEqual(opener.request.get_header("Authorization"), "Bearer mock-pdf-token")

    def test_client_rejects_conflicting_api_key(self):
        client = PdfServicesClient(
            base_url="https://pdf-services.adobe.io",
            token_provider=_Provider(),
            client_id="client-id",
        )
        with self.assertRaises(ValueError):
            client.request("GET", "assets", headers={"x-api-key": "other-client"})


if __name__ == "__main__":
    unittest.main()
