"""Domain model boundary for individual service tiers normal to supreme."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ModuleRecord:
    module_id: str = "individual_service_tiers_normal_to_supreme"
    status: str = "scaffold"
