"""Domain model boundary for individual communication social."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ModuleRecord:
    module_id: str = "individual_communication_social"
    status: str = "scaffold"
