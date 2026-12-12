"""Server ecosystem records and deployment evidence."""
from dataclasses import dataclass, asdict
@dataclass(frozen=True)
class ServerEvidence:
    source_url: str
    source_title: str
    retrieved_at: str
    verification_state: str
    evidence_note: str
@dataclass(frozen=True)
class ServerRecord:
    canonical_id: str
    display_name: str
    deployment_model: str
    lifecycle_status: str
    evidence: ServerEvidence | None = None
    def to_dict(self): return asdict(self)
