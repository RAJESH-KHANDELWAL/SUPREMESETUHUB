"""Domain model boundary for individual kyc verification."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ModuleRecord:
    module_id: str = "individual_kyc_verification"
    status: str = "scaffold"
