"""Owner-only Bada Business referral access.

Local validation does not verify external attribution or commissions.
"""
from ..links.platform_links import REFERRAL_CODE, REFERRAL_OWNER, list_platform_links


def is_owner_referral_url(url: str) -> bool:
    """Accept only exact URLs in the canonical owner registry."""
    from urllib.parse import urlsplit, parse_qs

    if not isinstance(url, str):
        return False
    if not any(record["url"] == url for record in list_platform_links()):
        return False
    parsed = urlsplit(url)
    if parsed.scheme != "https" or parsed.netloc != "www.badabusiness.com":
        return False
    if parsed.path == f"/digitaldukan/{REFERRAL_CODE}":
        return not parsed.query and not parsed.fragment
    return parse_qs(parsed.query).get("pp_code") == [REFERRAL_CODE] and not parsed.fragment


def list_owner_referrals() -> list[dict[str, str]]:
    """Return only canonical records bearing the owner's referral code."""
    return [record for record in list_platform_links()
            if is_owner_referral_url(record["url"])]


__all__ = ["REFERRAL_CODE", "REFERRAL_OWNER", "is_owner_referral_url", "list_owner_referrals"]
