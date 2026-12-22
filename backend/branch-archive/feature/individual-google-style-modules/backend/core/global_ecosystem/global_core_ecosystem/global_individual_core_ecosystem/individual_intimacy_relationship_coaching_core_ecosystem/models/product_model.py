"""Domain model boundary for individual intimacy relationship coaching."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ModuleRecord:
    module_id: str = "individual_intimacy_relationship_coaching"
    status: str = "scaffold"
