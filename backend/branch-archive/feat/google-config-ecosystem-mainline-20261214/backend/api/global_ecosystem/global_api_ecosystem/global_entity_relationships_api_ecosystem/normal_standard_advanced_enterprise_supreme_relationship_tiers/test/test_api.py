"""API contract tests for normal standard advanced enterprise supreme relationship tiers."""
from ..schemas.contracts import validate_create_request
def test_required_fields(): assert len(validate_create_request({}))==4
def test_valid_minimum_request(): assert validate_create_request({"relationship_id":"r1","subject_id":"e1","predicate":"owns","object_id":"e2"})==[]
