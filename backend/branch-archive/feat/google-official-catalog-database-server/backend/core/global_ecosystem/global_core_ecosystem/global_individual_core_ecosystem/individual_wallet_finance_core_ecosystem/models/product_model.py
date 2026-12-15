"""Domain model boundary for individual wallet finance."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ModuleRecord:
    module_id: str = "individual_wallet_finance"
    status: str = "scaffold"
