import json
import unittest
from pathlib import Path

from ..manager import GoogleEngineEcosystemManager


class FakeCalendarAPI:
    def __init__(self):
        self.calls = []

    def request(self, method, path, **kwargs):
        self.calls.append((method, path, kwargs))
        return {"offline": True}


class CatalogScopeTest(unittest.TestCase):
    def test_catalog_has_official_technical_evidence(self):
        data = json.loads(Path(__file__).with_name("catalog_scope.json").read_text(encoding="utf-8"))
        self.assertEqual(data["product"]["name"], "Google Calendar")
        self.assertEqual(data["mapping_status"], "OFFICIAL_TECHNICAL_EVIDENCE_FOUND")
        self.assertEqual(data["inventory_count"], 8)
        self.assertEqual(len(data["official_sources"]), 3)

    def test_api_manager_reports_official_contract_without_live_connection(self):
        from ....google_api_ecosystem.google_calendar_api_ecosystem.manager import GoogleProductAPIManager
        status = GoogleProductAPIManager().status()
        self.assertEqual(status["api_status"], "VERIFIED_OFFICIAL_API")
        self.assertEqual(len(status["documented_resource_groups"]), 8)
        self.assertTrue(GoogleProductAPIManager().is_implementable())
        self.assertFalse(status["live_connection_verified"])
        self.assertEqual(status["api_calls_performed"], 0)

    def test_calendar_adapter_dispatches_event_create_without_live_claim(self):
        service = FakeCalendarAPI()
        token_calls = []
        manager = GoogleEngineEcosystemManager()
        registered = manager.register_api_adapters(
            calendar_service=service,
            calendar_access_token_provider=lambda: token_calls.append(True) or "offline-token",
        )
        self.assertIn("google.calendar", registered)
        engine = manager.get("google.calendar")
        self.assertEqual(engine.health()["status"], "ADAPTER_CONFIGURED")
        result = engine.execute(
            "create_event",
            {
                "calendar_id": "primary",
                "body": {"summary": "Offline test", "start": {"date": "2026-12-08"},
                         "end": {"date": "2026-12-09"}},
            },
        )
        self.assertEqual(result, {"offline": True})
        self.assertEqual(service.calls, [
            ("POST", "/calendars/primary/events", {
                "access_token": "offline-token", "query": None,
                "body": {"summary": "Offline test", "start": {"date": "2026-12-08"},
                         "end": {"date": "2026-12-09"}},
            })
        ])
        self.assertEqual(token_calls, [True])
        self.assertFalse(engine.health()["live_connection_verified"])

    def test_calendar_adapter_encodes_ids_as_single_path_segments(self):
        service = FakeCalendarAPI()
        manager = GoogleEngineEcosystemManager()
        manager.register_api_adapters(
            calendar_service=service,
            calendar_access_token_provider=lambda: "offline-token",
        )
        manager.get("google.calendar").execute(
            "get_event", {"calendar_id": "team/a@example.com", "event_id": "event/one"}
        )
        self.assertEqual(service.calls[0][0:2], (
            "GET", "/calendars/team%2Fa%40example.com/events/event%2Fone"
        ))

    def test_calendar_adapter_rejects_invalid_payloads_before_token_or_api_call(self):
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
            with self.assertRaises((TypeError, ValueError)):
                engine.execute(operation, payload)
        self.assertEqual(token_calls, [])
        self.assertEqual(service.calls, [])

    def test_calendar_adapter_registration_requires_token_provider(self):
        manager = GoogleEngineEcosystemManager()
        with self.assertRaisesRegex(ValueError, "CALENDAR_ACCESS_TOKEN_PROVIDER_REQUIRED"):
            manager.register_api_adapters(calendar_service=FakeCalendarAPI())

    def test_calendar_adapter_rejects_empty_token_without_api_call(self):
        service = FakeCalendarAPI()
        manager = GoogleEngineEcosystemManager()
        manager.register_api_adapters(
            calendar_service=service,
            calendar_access_token_provider=lambda: "  ",
        )
        with self.assertRaisesRegex(RuntimeError, "CALENDAR_ACCESS_TOKEN_PROVIDER_RETURNED_NO_TOKEN"):
            manager.get("google.calendar").execute("list_calendars", {})
        self.assertEqual(service.calls, [])


if __name__ == "__main__":
    unittest.main()
