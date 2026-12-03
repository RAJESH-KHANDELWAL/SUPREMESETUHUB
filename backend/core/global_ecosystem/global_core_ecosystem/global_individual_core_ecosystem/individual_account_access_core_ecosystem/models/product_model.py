"""Domain model boundary for individual account access."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ModuleRecord:
    module_id: str = "individual_account_access"
    status: str = "scaffold"
