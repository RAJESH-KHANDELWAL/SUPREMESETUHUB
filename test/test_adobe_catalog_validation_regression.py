"""Regression coverage for Adobe catalog validation."""
import pytest

from backend.global_ecosystem.adobe_ecosystem.validators import validate_workflow_request


@pytest.mark.parametrize("payload", [
    None, [], "invalid",
    {"product": "photoshop", "operation": "export", "maturity": []},
    {"product": "photoshop", "operation": "export", "regions": [{}]},
    {"product": "photoshop", "operation": "export", "regions": [[]]},
])
def test_malformed_payload_returns_validation_error(payload):
    result = validate_workflow_request(payload)
    assert not result.valid
    assert result.errors


def test_valid_catalog_request():
    result = validate_workflow_request({
        "product": "photoshop", "operation": "export",
        "maturity": "professional", "regions": ["India", "Global"],
    })
    assert result.valid
    assert not result.errors
