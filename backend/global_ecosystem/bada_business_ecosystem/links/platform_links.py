"""Canonical Bada Business destination registry backed by shared JSON.

Recorded destinations do not establish current availability or attribution.
"""
import json
from pathlib import Path

_registry = json.loads(Path(__file__).with_suffix(".json").read_text(encoding="utf-8"))
REFERRAL_OWNER = _registry["referral_owner"]
REFERRAL_CODE = _registry["referral_code"]
PLATFORM_LINKS = _registry["links"]


def list_platform_links() -> list[dict[str, str]]:
    """Return a copy of the canonical Bada Business destination records."""
    return [dict(link) for link in PLATFORM_LINKS]
