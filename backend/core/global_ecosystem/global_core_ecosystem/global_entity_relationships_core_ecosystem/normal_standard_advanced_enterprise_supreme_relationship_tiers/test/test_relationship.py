"""CORE contract tests for normal standard advanced enterprise supreme relationship tiers."""
from ..schemas.validation import validate_relationship
def test_minimal_unverified_relationship(): assert validate_relationship({"relationship_id":"r1","subject_id":"e1","predicate":"owns","object_id":"e2"})==[]
def test_verified_relationship_requires_evidence(): assert "verified records require source_refs" in validate_relationship({"relationship_id":"r2","subject_id":"e1","predicate":"owns","object_id":"e2","status":"VERIFIED"})
