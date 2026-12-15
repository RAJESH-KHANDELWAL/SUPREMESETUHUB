"""Google Calendar product-specific REST API adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GoogleCalendarAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Calendar"
    API_ROOT = "https://www.googleapis.com/calendar/v3"


APIService = GoogleCalendarAPIService
__all__ = ["GoogleCalendarAPIService", "APIService"]
