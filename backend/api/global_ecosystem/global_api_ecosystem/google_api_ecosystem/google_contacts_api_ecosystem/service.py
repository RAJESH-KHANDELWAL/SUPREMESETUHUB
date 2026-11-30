"""Compatibility import for the canonical Google People API adapter.

Google Contacts uses the People API; this package intentionally re-exports the
same adapter rather than maintaining a duplicate transport implementation.
"""
from __future__ import annotations

from ..google_people_api_ecosystem.service import GooglePeopleAPIService

GoogleContactsAPIService = GooglePeopleAPIService
APIService = GooglePeopleAPIService

__all__ = ["GoogleContactsAPIService", "APIService"]
