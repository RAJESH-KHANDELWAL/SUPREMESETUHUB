"""iOS platform infrastructure metadata."""
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class IOSResource:
    resource_id: str
    platform: str = "iOS"
    version: str = ""
    build: str = ""
    architecture: str = ""
    source: str = "declared_metadata"

    def to_dict(self) -> dict:
        return asdict(self)
