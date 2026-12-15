"""Backward-compatible platform referral link view over the shared registry."""
from __future__ import annotations

from .link_registry import list_links_by_group

# Existing imports continue to receive the nine referral/platform records.
PLATFORM_LINKS = list_links_by_group("partner_referral")


def list_platform_links() -> list[dict[str, str]]:
    """Return a copy of the canonical Bada Business referral destinations."""
    return [dict(link) for link in PLATFORM_LINKS]
