"""Compatibility Core facade for the Google Contacts offering."""
from __future__ import annotations

from ..google_contacts_core_ecosystem.service import GoogleContactsCoreService


class GooglePeopleCoreService(GoogleContactsCoreService):
    """Backward-compatible name for the canonical Google Contacts Core service."""

    ECOSYSTEM_ID = GoogleContactsCoreService.ECOSYSTEM_ID
    ALIAS_OF = "GOOGLE-CONTACTS-CORE-ECOSYSTEM"


__all__ = ["GooglePeopleCoreService"]
