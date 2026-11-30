"""Read-only capability catalogue for Google Contacts / People API."""
from ..ecosystem_config import API_NAME, AVAILABILITY, PRODUCT_ID

CAPABILITIES = {
    "product_id": PRODUCT_ID,
    "api_name": API_NAME,
    "availability": AVAILABILITY,
    "read_contacts": True,
    "write_contacts": False,
    "admin_operations": False,
    "live": False,
}
