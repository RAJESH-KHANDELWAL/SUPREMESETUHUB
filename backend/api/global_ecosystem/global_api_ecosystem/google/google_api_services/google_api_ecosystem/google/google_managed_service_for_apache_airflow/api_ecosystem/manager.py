"""Google API offering manager for google_managed_service_for_apache_airflow."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_managed_service_for_apache_airflow"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
