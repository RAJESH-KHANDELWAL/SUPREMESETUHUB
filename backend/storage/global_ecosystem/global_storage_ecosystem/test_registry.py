"""Provider catalog tests aligned with the canonical STORAGE provider inventory."""
import pytest
from .registry import list_providers, get_provider


def test_provider_catalog_has_expected_inventory():
    providers = list_providers()
    provider_ids = [provider["provider_id"] for provider in providers]
    assert len(providers) >= 50
    assert len(provider_ids) == len(set(provider_ids))
    assert {"aws", "google", "google_drive"}.issubset(set(provider_ids))


def test_provider_lookup_is_case_insensitive():
    assert get_provider("AWS")["provider_id"] == "aws"
    assert get_provider("Google_Drive")["provider_id"] == "google_drive"


def test_provider_results_are_defensive_copies():
    values = list_providers()
    values[0]["capabilities"].append("tampered")
    assert "tampered" not in list_providers()[0]["capabilities"]


def test_unknown_provider_raises_key_error():
    with pytest.raises(KeyError):
        get_provider("unknown")
