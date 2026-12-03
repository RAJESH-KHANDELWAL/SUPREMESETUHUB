"""Domain model boundary for individual education learning."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ModuleRecord:
    module_id: str = "individual_education_learning"
    status: str = "scaffold"
