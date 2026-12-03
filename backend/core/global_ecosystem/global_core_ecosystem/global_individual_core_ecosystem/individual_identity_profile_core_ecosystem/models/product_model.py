"""Domain model boundary for individual identity profile."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ModuleRecord:
    module_id: str = "individual_identity_profile"
    status: str = "scaffold"
