"""Google Cloud catalog record models."""
from dataclasses import dataclass, asdict
@dataclass(frozen=True)
class CloudRecord:
    canonical_id: str
    display_name: str
    record_type: str
    category: str
    lifecycle_status: str
    source_url: str
    verification_state: str
    def to_dict(self): return asdict(self)
