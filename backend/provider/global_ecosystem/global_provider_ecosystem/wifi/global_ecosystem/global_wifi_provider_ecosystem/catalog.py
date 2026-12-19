"""Global WiFi Provider Ecosystem catalog; names are not verified integrations."""

ECOSYSTEM_ID = "provider.global_wifi"
ECOSYSTEM_NAME = "Global WiFi Provider Ecosystem"
ECOSYSTEM_PATH = "backend/provider/global_ecosystem/global_provider_ecosystem/wifi/global_ecosystem/global_wifi_provider_ecosystem"
PROVIDERS = (
    "google",
    "android",
    "apple",
    "microsoft",
    "linux",
    "router",
    "hotspot",
    "public_wifi",
    "adapters",
    "integrations",
)
STATUS = "architecture_scaffold"
LIVE_INTEGRATION_VERIFIED = False


def get_catalog() -> dict:
    return {
        "ecosystem_id": ECOSYSTEM_ID,
        "name": ECOSYSTEM_NAME,
        "path": ECOSYSTEM_PATH,
        "status": STATUS,
        "live_integration_verified": LIVE_INTEGRATION_VERIFIED,
        "providers": list(PROVIDERS),
    }
