"""Focused contract tests for the Google SERVER provider adapter package."""

from backend.server.global_ecosystem.global_server_ecosystem.google_server_server_ecosystem import (
    ADAPTER_CLASS,
    DISPLAY_NAME,
    LAYER,
    OWNING_DOMAIN,
    PACKAGE_KIND,
    PROVIDER_ID,
    describe_server_provider,
)


def test_provider_identity_is_canonical():
    assert PROVIDER_ID == "google"
    assert DISPLAY_NAME == "Google Cloud"
    assert OWNING_DOMAIN == "SERVER"


def test_server_package_declares_server_provider_kind():
    assert LAYER == "SERVER"
    assert PACKAGE_KIND == "PROVIDER_SERVER_ECOSYSTEM"


def test_description_matches_exported_provider_contract():
    description = describe_server_provider()
    assert description["layer"] == LAYER
    assert description["provider_id"] == PROVIDER_ID
    assert description["display_name"] == DISPLAY_NAME
    assert description["owning_domain"] == OWNING_DOMAIN
    assert description["package_kind"] == PACKAGE_KIND
    assert description["adapter_class"] == ADAPTER_CLASS.__name__
    assert description["connection_status"] == "NOT_PROBED"


def test_adapter_is_injectable_and_does_not_probe_live_google():
    adapter = ADAPTER_CLASS()
    assert adapter.provider_id == PROVIDER_ID
    assert adapter.display_name == DISPLAY_NAME
    assert adapter.describe()["connection_status"] == "NOT_CONFIGURED"
    assert adapter.health()["external_connection"] == "NOT_ATTEMPTED"
