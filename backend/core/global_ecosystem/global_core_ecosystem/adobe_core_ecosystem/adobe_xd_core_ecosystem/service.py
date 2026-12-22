"""Read-only Core status surface; no provider API calls."""


def adobe_xd_core_status() -> dict[str, object]:
    return {
        "provider": "adobe",
        "product_key": "adobe_xd",
        "product_name": "Adobe XD",
        "package_status": "SCAFFOLDED",
        "product_lifecycle_status": "MAINTENANCE_MODE",
        "live_connection_verified": False,
        "credentials_configured": False,
        "implementation_note": "Adobe confirms XD remains in maintenance mode; existing-customer bug and security/privacy support continues, but ongoing feature development is not planned.",
    }
