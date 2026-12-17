"""Domain model boundary for individual sexual wellness education."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ModuleRecord:
    module_id: str = "individual_sexual_wellness_education"
    status: str = "scaffold"
