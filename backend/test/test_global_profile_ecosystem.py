"""Contract tests for the Global Profile Ecosystem metadata scaffold."""
import pytest

from backend.profiles.profile.global_ecosystem.global_profile_ecosystem.manager import (
    GlobalProfileEcosystemManager,
)


def test_profile_reference_requires_permanent_master_identity():
    manager = GlobalProfileEcosystemManager()
    with pytest.raises(ValueError, match="master_id"):
        manager.validate_profile_reference({
            "profile_id": "PRF-1", "profile_name": "Student", "profile_type": "STUDENT"
        })


def test_profile_reference_accepts_multiple_profile_categories_for_one_identity():
    manager = GlobalProfileEcosystemManager()
    record = manager.validate_profile_reference({
        "profile_id": "PRF-2", "master_id": "USR-123",
        "profile_name": "Student Profile", "profile_type": "student",
    })
    assert record["master_id"] == "USR-123"
    assert record["profile_type"] == "STUDENT"
    assert record["persisted"] is False


def test_unknown_profile_category_is_rejected():
    manager = GlobalProfileEcosystemManager()
    with pytest.raises(ValueError, match="profile_type"):
        manager.validate_profile_reference({
            "profile_id": "PRF-3", "master_id": "USR-123",
            "profile_name": "Unknown", "profile_type": "UNKNOWN",
        })


def test_readiness_does_not_claim_production_ready():
    readiness = GlobalProfileEcosystemManager().readiness()
    assert readiness["architecture_ready"] is True
    assert readiness["runtime_ready"] is False
    assert readiness["production_ready"] is False
