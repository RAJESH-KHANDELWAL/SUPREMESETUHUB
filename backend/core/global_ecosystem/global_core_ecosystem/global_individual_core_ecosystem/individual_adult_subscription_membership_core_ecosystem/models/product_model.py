"""Domain model boundary for individual adult subscription membership."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ModuleRecord:
    module_id: str = "individual_adult_subscription_membership"
    status: str = "scaffold"
