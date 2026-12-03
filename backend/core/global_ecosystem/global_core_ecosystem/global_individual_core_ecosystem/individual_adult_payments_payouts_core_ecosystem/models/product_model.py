"""Domain model boundary for individual adult payments payouts."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ModuleRecord:
    module_id: str = "individual_adult_payments_payouts"
    status: str = "scaffold"
