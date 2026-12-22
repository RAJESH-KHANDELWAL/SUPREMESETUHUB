"""Domain model boundary for individual adult performer rights consent."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ModuleRecord:
    module_id: str = "individual_adult_performer_rights_consent"
    status: str = "scaffold"
