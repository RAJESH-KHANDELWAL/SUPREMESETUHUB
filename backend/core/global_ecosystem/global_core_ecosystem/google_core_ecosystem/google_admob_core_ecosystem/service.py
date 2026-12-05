"""Public service facade for Google AdMob Core metadata."""
from .services_core_service import ProductCoreService

service = ProductCoreService()


def describe() -> dict:
    return service.describe()


def readiness() -> dict:
    return service.readiness()
