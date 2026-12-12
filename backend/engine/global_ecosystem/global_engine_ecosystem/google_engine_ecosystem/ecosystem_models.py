"""Catalog evidence and record models."""
from dataclasses import dataclass, asdict
@dataclass(frozen=True)
class OfficialEvidence:
    source_url: str
    source_title: str
    retrieved_at: str
    verification_state: str
    evidence_note: str
@dataclass(frozen=True)
class EcosystemRecord:
    canonical_id: str
    display_name: str
    record_type: str
    lifecycle_status: str
    evidence: OfficialEvidence | None = None
    def to_dict(self): return asdict(self)
