"""Provider-neutral operating-system resource metadata."""
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class OSResource:
    resource_id: str
    family: str
    version: str = ""
    architecture: str = ""
    source: str = "declared_metadata"

    def to_dict(self) -> dict:
        return asdict(self)
