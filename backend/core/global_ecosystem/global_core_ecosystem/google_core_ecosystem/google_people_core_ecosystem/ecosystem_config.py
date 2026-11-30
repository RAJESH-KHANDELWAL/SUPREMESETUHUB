"""Canonical Google Contacts / People API Core metadata."""
PRODUCT_ID = "contacts"
PRODUCT_NAME = "Google Contacts"
CATEGORY = "CONTACTS"
API_NAME = "People API"
INTEGRATION_MODE = "USER_OAUTH"
AVAILABILITY = "API_AVAILABLE"
AUTHENTICATION_METHOD = "Google OAuth 2.0 with least-privilege People API scopes"
REQUIRED_SCOPES = ["https://www.googleapis.com/auth/contacts.readonly"]
LIVE_CONNECTION_ENABLED = False
PACKAGE_ROLE = "COMPATIBILITY_ALIAS"
ALIAS_OF = "google_contacts_core_ecosystem"
