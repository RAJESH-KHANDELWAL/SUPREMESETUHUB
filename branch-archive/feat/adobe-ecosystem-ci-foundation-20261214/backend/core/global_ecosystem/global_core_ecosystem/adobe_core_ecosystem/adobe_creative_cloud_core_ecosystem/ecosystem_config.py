"""Configuration metadata for Adobe Creative Cloud; no credentials or network clients."""

PROVIDER = "adobe"
PRODUCT_KEY = "creative_cloud"
PRODUCT_ID = PRODUCT_KEY  # Backward-compatible name used by the manifest contract.
PRODUCT_NAME = "Adobe Creative Cloud"
PACKAGE_STATUS = "SCAFFOLDED"
LIVE_CONNECTION_VERIFIED = False
LIVE_CONNECTION_ENABLED = LIVE_CONNECTION_VERIFIED  # Compatibility alias; not a claim of connectivity.
