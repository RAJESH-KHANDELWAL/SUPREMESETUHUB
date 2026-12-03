"""Domain model boundary for india individual services."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ModuleRecord:
    module_id: str = "india_individual_services"
    status: str = "scaffold"
