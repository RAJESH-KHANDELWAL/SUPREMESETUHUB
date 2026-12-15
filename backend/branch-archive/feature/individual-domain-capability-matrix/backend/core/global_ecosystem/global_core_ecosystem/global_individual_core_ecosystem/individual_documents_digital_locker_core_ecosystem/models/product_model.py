"""Domain model boundary for individual documents digital locker."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ModuleRecord:
    module_id: str = "individual_documents_digital_locker"
    status: str = "scaffold"
