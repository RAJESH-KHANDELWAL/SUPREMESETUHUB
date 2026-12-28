"""Registration destination lookup; no form submission or customer data storage."""
from ..referrals import list_owner_referrals


def get_registration_url(program_id: str) -> str | None:
    """Return the owner's canonical destination, or None for unknown IDs."""
    return next((record["url"] for record in list_owner_referrals()
                 if record["id"] == program_id), None)


__all__ = ["get_registration_url"]
