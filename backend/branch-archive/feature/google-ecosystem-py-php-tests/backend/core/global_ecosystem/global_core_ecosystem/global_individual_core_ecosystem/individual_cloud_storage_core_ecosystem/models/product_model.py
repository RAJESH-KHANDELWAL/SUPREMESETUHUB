"""Domain model boundary for individual cloud storage."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ModuleRecord:
    module_id: str = "individual_cloud_storage"
    status: str = "scaffold"
