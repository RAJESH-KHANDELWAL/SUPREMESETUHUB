"""API family discovery descriptor; no network request is executed."""
from .manager import get_package_metadata

def describe_service(): return {**get_package_metadata(),"service_kind":"API_FAMILY","execution_enabled":False}
