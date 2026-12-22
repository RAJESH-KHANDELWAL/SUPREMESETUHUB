import pytest

from backend.global_ecosystem.global_feature_ecosystem import (
    FeatureDefinition,
    FeatureRegistry,
    FeatureService,
)


def test_register_and_resolve_feature():
    registry = FeatureRegistry()
    registry.register(FeatureDefinition("profile", "Profile Management"))
    service = FeatureService(registry)
    assert service.is_enabled("profile") is True
    assert service.available_features() == ("profile",)


def test_disabled_feature_is_not_available():
    registry = FeatureRegistry()
    registry.register(FeatureDefinition("billing", "Billing", enabled=False))
    service = FeatureService(registry)
    assert service.is_enabled("billing") is False
    assert service.available_features() == ()


def test_duplicate_feature_key_is_rejected():
    registry = FeatureRegistry()
    registry.register(FeatureDefinition("profile", "Profile"))
    with pytest.raises(ValueError):
        registry.register(FeatureDefinition("profile", "Duplicate"))


def test_invalid_feature_metadata_is_rejected():
    with pytest.raises(ValueError):
        FeatureDefinition("", "Missing key")
