from dataclasses import dataclass
@dataclass
class DomainRecord:
    record_id: str
    status: str = "draft"
