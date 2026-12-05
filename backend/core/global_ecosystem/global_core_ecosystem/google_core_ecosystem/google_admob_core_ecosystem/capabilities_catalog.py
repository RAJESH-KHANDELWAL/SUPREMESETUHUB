"""Declared AdMob capabilities; this catalogue does not enable live operations."""
from .ecosystem_config import PRODUCT_ID, API_NAME, AVAILABILITY

CAPABILITIES = {
    "product_id": PRODUCT_ID,
    "api_name": API_NAME,
    "availability": AVAILABILITY,
    "write_enabled": False,
    "admin_enabled": False,
    "live": False,
}
