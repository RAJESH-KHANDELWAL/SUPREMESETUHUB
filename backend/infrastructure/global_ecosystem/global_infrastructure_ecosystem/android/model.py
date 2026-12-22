"""Android platform infrastructure metadata."""
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class AndroidResource:
    resource_id: str
    platform: str = "Android"
    version: str = ""
    api_level: int | None = None
    architecture: str = ""
    source: str = "declared_metadata"

    def to_dict(self) -> dict:
        return asdict(self)
