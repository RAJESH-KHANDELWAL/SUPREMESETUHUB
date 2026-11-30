"""Google Core offering manager for google_managed_service_for_apache_airflow."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_managed_service_for_apache_airflow"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
