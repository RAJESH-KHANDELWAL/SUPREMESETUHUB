"""Tests for provider-neutral Google model contracts."""
import pytest
from backend.model.global_ecosystem.global_model_ecosystem.google_model_ecosystem.models import GoogleProviderReference


def test_google_provider_reference_accepts_supported_environment():
    reference = GoogleProviderReference(project_id="demo-project", region="asia-south1", environment="production")
    assert reference.validate() is reference


def test_google_provider_reference_rejects_blank_identifiers():
    with pytest.raises(ValueError, match="project_id cannot be blank"):
        GoogleProviderReference(project_id=" ").validate()


def test_google_provider_reference_rejects_unknown_environment():
    with pytest.raises(ValueError, match="Unsupported environment"):
        GoogleProviderReference(environment="preview").validate()
