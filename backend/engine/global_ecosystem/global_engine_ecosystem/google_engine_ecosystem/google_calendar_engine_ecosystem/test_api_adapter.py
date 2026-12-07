"""Offline contract tests for the injected Google Calendar ENGINE adapter."""
import pytest

from ..manager import GoogleEngineEcosystemManager


class FakeCalendarAPI:
    def __init__(self):
        self.calls = []

    def request(self, method, path, **kwargs):
        self.calls.append((method, path, kwargs))
        return {"offline": True}


def test_calendar_adapter_dispatches_documented_events_and_calendar_routes():
    service = FakeCalendarAPI()
    token_calls = []
    manager = GoogleEngineEcosystemManager()
    registered = manager.register_api_adapters(
        calendar_service=service,
        calendar_access_token_provider=lambda: token_calls.append(True) or "offline-token",
    )

    assert "google.calendar" in registered
    engine = manager.get("google.calendar")
    assert engine.health()["status"] == "ADAPTER_CONFIGURED"

    result = engine.execute(
        "create_event",
        {
            "calendar_id": "primary",
            "body": {"summary": "Offline test", "start": {"date": "2026-12-08"},
                     "end": {"date": "2026-12-09"}},
        },
    )
    assert result == {"offline": True}
    assert service.calls == [
        ("POST", "/calendars/primary/events", {
            "access_token": "offline-token", "query": None,
            "body": {"summary": "Offline test", "start": {"date": "2026-12-08"},
                     "end": {"date": "2026-12-09"}},
        })
    ]
    assert token_calls == [True]
    assert engine.health()["live_connection_verified"] is False


def test_calendar_adapter_encodes_calendar_and_event_ids_as_single_path_segments():
    service = FakeCalendarAPI()
    manager = GoogleEngineEcosystemManager()
    manager.register_api_adapters(
        calendar_service=service,
        calendar_access_token_provider=lambda: "offline-token",
    )

    manager.get("google.calendar").execute(
        "get_event", {"calendar_id": "team/a@example.com", "event_id": "event/one"}
    )
    assert service.calls[0][0:2] == (
        "GET", "/calendars/team%2Fa%40example.com/events/event%2Fone"
    )


def test_calendar_adapter_rejects_invalid_payloads_before_token_or_api_call():
    service = FakeCalendarAPI()
    token_calls = []
    manager = GoogleEngineEcosystemManager()
    manager.register_api_adapters(
        calendar_service=service,
        calendar_access_token_provider=lambda: token_calls.append(True) or "offline-token",
    )
    engine = manager.get("google.calendar")

    invalid = [
        ("unknown_operation", {}),
        ("get_event", {"calendar_id": "primary"}),
        ("create_event", {"calendar_id": "primary", "body": "not-an-object"}),
        ("freebusy", {"body": {"items": "not-a-list"}}),
        ("list_events", {"calendar_id": "  "}),
        ("list_events", {"calendar_id": "primary", "query": "not-a-dictionary"}),
    ]
    for operation, payload in invalid:
        with pytest.raises((TypeError, ValueError)):
            engine.execute(operation, payload)

    assert token_calls == []
    assert service.calls == []


def test_calendar_adapter_registration_requires_injected_token_provider():
    manager = GoogleEngineEcosystemManager()
    with pytest.raises(ValueError, match="CALENDAR_ACCESS_TOKEN_PROVIDER_REQUIRED"):
        manager.register_api_adapters(calendar_service=FakeCalendarAPI())


def test_calendar_adapter_rejects_empty_token_without_calling_api():
    service = FakeCalendarAPI()
    manager = GoogleEngineEcosystemManager()
    manager.register_api_adapters(
        calendar_service=service,
        calendar_access_token_provider=lambda: "  ",
    )

    with pytest.raises(RuntimeError, match="CALENDAR_ACCESS_TOKEN_PROVIDER_RETURNED_NO_TOKEN"):
        manager.get("google.calendar").execute("list_calendars", {})
    assert service.calls == []
