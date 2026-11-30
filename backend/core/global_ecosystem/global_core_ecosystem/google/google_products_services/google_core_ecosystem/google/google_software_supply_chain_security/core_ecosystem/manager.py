"""Google Core offering manager for google_software_supply_chain_security."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_software_supply_chain_security"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
