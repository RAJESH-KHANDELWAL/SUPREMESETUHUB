"""Google API offering manager for google_software_supply_chain_security."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_software_supply_chain_security"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
