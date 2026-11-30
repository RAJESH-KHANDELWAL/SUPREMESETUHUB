"""Google Core offering manager for google_play_games."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_play_games"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
