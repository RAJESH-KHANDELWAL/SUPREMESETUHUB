"""Google provider integration domain and product-family catalog."""
from .manager import GoogleDomainManager, get_manager
from .catalog import GOOGLE_PROVIDER, get_google_catalog

DOMAIN_ID = "GOOGLE"
__all__ = ["DOMAIN_ID", "GoogleDomainManager", "get_manager", "GOOGLE_PROVIDER", "get_google_catalog"]
