"""Google Payments & Wallet CORE catalog; metadata only."""

CATALOG = {
    "provider_id": "google",
    "provider_name": "Google",
    "domain_id": "PAYMENTS_WALLET",
    "domain_name": "Payments & Wallet",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "live_connection_verified": False,
    "api_calls_performed": 0,
    "services": [
        {
            "id": "GOOGLE_PAYMENTS_WALLET_1",
            "name": "Google Pay API",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_PAYMENTS_WALLET_2",
            "name": "Google Wallet API",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        },
        {
            "id": "GOOGLE_PAYMENTS_WALLET_3",
            "name": "Play Billing",
            "availability": "VERIFY_OFFICIAL_DOCUMENTATION",
            "adapter_status": "NOT_IMPLEMENTED"
        }
    ]
}


def get_catalog():
    return CATALOG
