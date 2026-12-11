# Offline checks for the Google Engine provider manager and package inventory.
from copy import deepcopy
from datetime import date
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

import pytest

from . import manager as manager_module
from .catalog import CHILD_ECOSYSTEMS
from .manager import GoogleEngineEcosystemManager
from .structure_audit import audit_structure

REQUIRED = (
    "README.md",
    "catalog_scope.json",
    "manager.py",
    "manager.php",
    "test_manager.py",
    "test.py",
)



def test_mapping_matrix_snapshot_date_is_valid_and_matches_declared_inventory():
    root = Path(__file__).resolve().parent
    matrix = json.loads(
        (root / "product_engine_mapping_matrix.json").read_text(encoding="utf-8")
    )
    date.fromisoformat(matrix["snapshot_date"])
    assert matrix["repository_package_count"] == len(matrix["packages"])

def test_engine_manager_discovers_all_google_product_packages():
    status = GoogleEngineEcosystemManager().status()
    assert status["layer"] == "ENGINE"
    assert status["product_ecosystem_count"] == len(CHILD_ECOSYSTEMS)
    assert status["live_connection_verified"] is False
    assert status["technical_mapping_verified_count"] == 135
    assert status["technical_mapping_pending_count"] == 0
    assert status["repository_contract_only_count"] == 0
    assert status["no_public_api_documented_count"] == 9
    assert status["product_retired_or_merged_count"] == 3
    assert status["no_public_api_or_retired_count"] == 12
    assert status["technical_mapping_counts_reconcile"] is True
    assert status["live_connection_verified_count"] == 0
    assert status["remote_workloads_executed"] == 0


def test_repository_contract_only_mapping_is_counted_separately(monkeypatch):
    index = deepcopy(manager_module.load_index())
    index["product_ecosystems"][0]["technical_mapping_status"] = "REPOSITORY_CONTRACT_ONLY"
    index["product_ecosystems"][0]["live_connection_verified"] = False
    monkeypatch.setattr(manager_module, "load_index", lambda: index)

    status = GoogleEngineEcosystemManager().status()
    # Move Gmail from official-evidence mapping to repository-contract-only;
    # remaining official mappings stay verified; no-API and retired rows remain separate.
    assert status["technical_mapping_verified_count"] == 134
    assert status["technical_mapping_pending_count"] == 0
    assert status["repository_contract_only_count"] == 1
    assert status["no_public_api_documented_count"] == 9
    assert status["product_retired_or_merged_count"] == 3
    assert status["technical_mapping_status_counts"]["REPOSITORY_CONTRACT_ONLY"] == 1
    assert status["technical_mapping_counts_reconcile"] is True


def test_every_discovered_product_package_has_required_scaffold_files():
    root = Path(__file__).resolve().parent
    folders = [
        p for p in root.iterdir()
        if p.is_dir()
        and p.name.startswith("google_")
        and p.name.endswith("_engine_ecosystem")
    ]
    assert len(folders) == len(CHILD_ECOSYSTEMS)
    for folder in folders:
        for filename in REQUIRED:
            assert (folder / filename).is_file(), f"{folder.name} missing {filename}"


def test_root_structure_audit_checks_both_catalogues_and_identity_parity(monkeypatch):
    # A push to main must enforce the complete inventory; partial inventory is
    # permitted only for pull requests / split branches.
    monkeypatch.setenv("GITHUB_EVENT_NAME", "push")
    monkeypatch.setenv("GITHUB_REF", "refs/heads/main")
    monkeypatch.setenv("GITHUB_HEAD_REF", "")
    report = audit_structure()
    assert report["allow_partial_inventory"] is False, report
    scope_diagnostics = {
        key: report[key]
        for key in (
            "scope_identity_mismatches", "scope_mapping_status_mismatches",
            "scope_live_status_mismatches", "scope_schema_issues",
            "scope_source_mismatches", "index_mapping_status_mismatches",
            "index_live_status_mismatches", "matrix_evidence_issues",
        ) if report.get(key)
    }
    assert not scope_diagnostics, scope_diagnostics
    assert report["status"] in {"ok", "partial"}, report
    assert report["matrix_count_matches"] is True
    assert report["matrix_inventory_matches"] is True
    assert report["matrix_declared_count_matches"] is True
    assert report["matrix_missing_folders"] == []
    assert report["matrix_duplicate_packages"] == []
    assert report["index_inventory_matches"] is True
    assert report["index_missing_folders"] == []
    assert report["index_duplicate_folders"] == []
    assert report["index_identity_mismatches"] == []
    assert report["index_mapping_status_mismatches"] == []
    assert report["index_live_status_mismatches"] == []
    assert report["matrix_evidence_issues"] == []
    manager_status = GoogleEngineEcosystemManager().status()
    assert report["technical_mapping_verified_count"] == manager_status["technical_mapping_verified_count"]
    assert report["live_integration_verified_count"] == manager_status["live_connection_verified_count"]
    assert report["technical_mapping_status"] == (
        "VERIFIED" if report["technical_mapping_verified_count"] == report["folder_count"]
        else "PARTIAL" if report["technical_mapping_verified_count"]
        else "PENDING"
    )
    assert report["folder_count"] == len(CHILD_ECOSYSTEMS)



def test_root_structure_audit_allows_partial_inventory_for_engine_split_pull_request(monkeypatch):
    monkeypatch.setenv("GITHUB_EVENT_NAME", "pull_request")
    monkeypatch.setenv("GITHUB_REF", "refs/pull/123/merge")
    monkeypatch.setenv("GITHUB_HEAD_REF", "split/google-engine-products-h-m-2026-12-10")
    report = audit_structure()
    assert report["allow_partial_inventory"] is True, report


def test_python_and_php_provider_entry_points_exist():
    root = Path(__file__).resolve().parent
    assert (root / "manager.py").is_file()
    assert (root / "manager.php").is_file()



def test_explicit_gmail_api_service_is_wired_to_engine_dispatch():
    class FakeGmailAPI:
        def __init__(self):
            self.sent = None

        def send_email(self, **kwargs):
            self.sent = kwargs
            return {"message_id": "offline-test"}

    service = FakeGmailAPI()
    manager = GoogleEngineEcosystemManager()
    registered = manager.register_api_adapters(gmail_service=service)

    assert "google.gmail" in registered
    engine = manager.get("google.gmail")
    assert engine.health()["status"] == "ADAPTER_CONFIGURED"
    assert engine.health()["live_connection_verified"] is False
    result = engine.execute(
        "send_email",
        {"to": "test@example.com", "subject": "Test", "body": "Offline"},
    )
    assert result == {"message_id": "offline-test"}
    assert service.sent == {
        "to": "test@example.com",
        "subject": "Test",
        "body": "Offline",
        "cc": None,
    }


def test_explicit_drive_api_service_uses_injected_token_provider():
    class FakeDriveAPI:
        def __init__(self):
            self.request_args = None

        def request(self, method, path, **kwargs):
            self.request_args = (method, path, kwargs)
            return {"files": []}

    service = FakeDriveAPI()
    token_calls = []
    manager = GoogleEngineEcosystemManager()
    manager.register_api_adapters(
        drive_service=service,
        drive_access_token_provider=lambda: token_calls.append("called") or "offline-token",
    )

    engine = manager.get("google.drive")
    result = engine.execute(
        "request",
        {"method": "GET", "path": "/files", "query": {"pageSize": 5}},
    )
    assert result == {"files": []}
    assert token_calls == ["called"]
    assert service.request_args == (
        "GET",
        "/files",
        {
            "access_token": "offline-token",
            "query": {"pageSize": 5},
            "body": None,
        },
    )
    assert engine.health()["live_connection_verified"] is False


def test_drive_adapter_requires_token_provider_and_rejects_token_in_payload():
    class FakeDriveAPI:
        def request(self, method, path, **kwargs):
            return {}

    manager = GoogleEngineEcosystemManager()
    try:
        manager.register_api_adapters(drive_service=FakeDriveAPI())
    except ValueError as exc:
        assert str(exc) == "DRIVE_ACCESS_TOKEN_PROVIDER_REQUIRED"
    else:
        raise AssertionError("Drive registration must require an injected token provider")

    manager.register_api_adapters(
        drive_service=FakeDriveAPI(),
        drive_access_token_provider=lambda: "offline-token",
    )
    engine = manager.get("google.drive")
    try:
        engine.execute(
            "request",
            {"method": "GET", "path": "/files", "access_token": "untrusted"},
        )
    except ValueError as exc:
        assert str(exc) == "DRIVE_REQUEST_PAYLOAD_CONTAINS_UNSUPPORTED_FIELDS"
    else:
        raise AssertionError("ENGINE payload must not accept access tokens")


def test_api_adapter_registration_is_explicit_and_does_not_claim_live_access():
    manager = GoogleEngineEcosystemManager()
    assert manager.registry.count() == 0
    status = manager.status()
    assert status["registered_runtime_item_count"] == 0
    assert status["live_connection_verified"] is False

def test_api_adapter_batch_registration_is_atomic_on_existing_drive_conflict():
    class FakeGmailAPI:
        def send_email(self, **kwargs):
            return {"message_id": "offline-test"}

    class FakeDriveAPI:
        def request(self, method, path, **kwargs):
            return {}

    manager = GoogleEngineEcosystemManager()
    existing_drive = object()
    manager.register("google.drive", existing_drive)

    try:
        manager.register_api_adapters(
            gmail_service=FakeGmailAPI(),
            drive_service=FakeDriveAPI(),
            drive_access_token_provider=lambda: "offline-token",
        )
    except ValueError as exc:
        assert str(exc) == "ENGINE_ALREADY_REGISTERED: google.drive"
    else:
        raise AssertionError("Conflicting Drive registration must fail")

    # The Gmail adapter must not be left partially registered.
    assert manager.get("google.gmail") is None
    assert manager.get("google.drive") is existing_drive
    assert manager.registry.count() == 1


def test_engine_registry_register_many_rejects_duplicate_batch_without_mutation():
    from .registry import EngineRegistry

    registry = EngineRegistry()
    try:
        registry.register_many({" google.gmail ": object(), "google.gmail": object()})
    except ValueError as exc:
        assert str(exc) == "ENGINE_DUPLICATE_ID_IN_REGISTRATION_BATCH: google.gmail"
    else:
        raise AssertionError("Duplicate normalized IDs must be rejected")

    assert registry.count() == 0

def test_gmail_adapter_normalizes_recipient_headers_and_preserves_body():
    class FakeGmailAPI:
        def __init__(self):
            self.sent = None

        def send_email(self, **kwargs):
            self.sent = kwargs
            return {"message_id": "normalized-offline-test"}

    service = FakeGmailAPI()
    manager = GoogleEngineEcosystemManager()
    manager.register_api_adapters(gmail_service=service)

    result = manager.get("google.gmail").execute(
        "send_email",
        {
            "to": "  person@example.com  ",
            "subject": "  Quarterly update  ",
            "body": "  Keep this body exactly as supplied.  ",
            "cc": "   ",
        },
    )

    assert result == {"message_id": "normalized-offline-test"}
    assert service.sent == {
        "to": "person@example.com",
        "subject": "Quarterly update",
        "body": "  Keep this body exactly as supplied.  ",
        "cc": None,
    }


def test_gmail_adapter_rejects_missing_or_wrongly_typed_fields_before_api_call():
    class FakeGmailAPI:
        def __init__(self):
            self.calls = 0

        def send_email(self, **kwargs):
            self.calls += 1
            return {}

    service = FakeGmailAPI()
    manager = GoogleEngineEcosystemManager()
    manager.register_api_adapters(gmail_service=service)
    engine = manager.get("google.gmail")

    invalid_payloads = [
        {"to": "", "subject": "Subject", "body": "Body"},
        {"to": "person@example.com", "subject": None, "body": "Body"},
        {"to": "person@example.com", "subject": "Subject", "body": "Body", "cc": 7},
    ]
    for payload in invalid_payloads:
        try:
            engine.execute("send_email", payload)
        except (TypeError, ValueError):
            pass
        else:
            raise AssertionError("Invalid Gmail payload must be rejected")
    assert service.calls == 0


def test_drive_adapter_normalizes_method_and_trims_request_path():
    class FakeDriveAPI:
        def __init__(self):
            self.request_args = None

        def request(self, method, path, **kwargs):
            self.request_args = (method, path, kwargs)
            return {"files": []}

    service = FakeDriveAPI()
    manager = GoogleEngineEcosystemManager()
    manager.register_api_adapters(
        drive_service=service,
        drive_access_token_provider=lambda: "offline-token",
    )

    result = manager.get("google.drive").execute(
        "request",
        {"method": " get ", "path": "  /files  "},
    )
    assert result == {"files": []}
    assert service.request_args == (
        "GET",
        "/files",
        {"access_token": "offline-token", "query": None, "body": None},
    )


def test_drive_adapter_rejects_invalid_request_before_token_acquisition():
    class FakeDriveAPI:
        def request(self, method, path, **kwargs):
            raise AssertionError("Invalid request must not reach API service")

    token_calls = []
    manager = GoogleEngineEcosystemManager()
    manager.register_api_adapters(
        drive_service=FakeDriveAPI(),
        drive_access_token_provider=lambda: token_calls.append("called") or "offline-token",
    )
    engine = manager.get("google.drive")

    invalid_payloads = [
        {"method": "TRACE", "path": "/files"},
        {"method": "GET", "path": "https://attacker.example/files"},
        {"method": "GET", "path": "//attacker.example/files"},
        {"method": "GET", "path": "\\\\attacker.example\\files"},
        {"method": "GET", "path": "/files/%2e%2e/private"},
        {"method": "GET", "path": "/files/%00private"},
        {"method": "GET", "path": "/files/%0d%0aheader"},
        {"method": "GET", "path": "/files?redirect=https://attacker.example"},
        {"method": "GET", "path": "/files#fragment"},
        {"method": "GET", "path": "/files", "query": "not-a-dictionary"},
        {"method": "POST", "path": "/files", "body": "not-json-data"},
    ]
    for payload in invalid_payloads:
        try:
            engine.execute("request", payload)
        except (TypeError, ValueError):
            pass
        else:
            raise AssertionError("Invalid Drive request must be rejected")
    assert token_calls == []


def test_manager_status_reports_runtime_registry_observability():
    manager = GoogleEngineEcosystemManager()
    status = manager.status()
    assert status["runtime_registry_available"] is True
    assert status["registered_runtime_item_count"] == manager.registry.count()

    # The PHP manager is a read-only metadata facade, not a runtime registry.
    php_manager = Path(__file__).resolve().with_name("manager.php").read_text(encoding="utf-8")
    assert "'registered_runtime_item_count' => null" in php_manager
    assert "'runtime_registry_available' => false" in php_manager

def _php_manager_status_error(index_data):
    php = shutil.which("php")
    if php is None:
        pytest.skip("PHP CLI is not installed")

    with tempfile.TemporaryDirectory() as temporary_directory:
        root = Path(temporary_directory)
        manager_path = root / "manager.php"
        manager_path.write_text(
            Path(__file__).with_name("manager.php").read_text(encoding="utf-8"),
            encoding="utf-8",
        )
        (root / "product_ecosystem_index.json").write_text(
            json.dumps(index_data),
            encoding="utf-8",
        )
        script = (
            f"require {json.dumps(str(manager_path))}; "
            "try { GoogleEngineEcosystemManager::status(); echo 'ACCEPTED'; } "
            "catch (Throwable $error) { echo $error->getMessage(); }"
        )
        result = subprocess.run(
            [php, "-r", script],
            check=True,
            capture_output=True,
            text=True,
        )
        return result.stdout


def test_php_manager_status_counts_no_api_and_retired_products_separately():
    php = shutil.which("php")
    if php is None:
        pytest.skip("PHP CLI is not installed")

    manager_path = Path(__file__).with_name("manager.php")
    script = (
        f"require {json.dumps(str(manager_path))}; "
        "echo json_encode(GoogleEngineEcosystemManager::status(), JSON_THROW_ON_ERROR);"
    )
    result = subprocess.run(
        [php, "-r", script],
        check=True,
        capture_output=True,
        text=True,
    )
    status = json.loads(result.stdout)
    assert status["technical_mapping_verified_count"] == 135
    assert status["technical_mapping_pending_count"] == 0
    assert status["no_public_api_documented_count"] == 9
    assert status["product_retired_or_merged_count"] == 3
    assert status["technical_mapping_counts_reconcile"] is True


def test_php_manager_rejects_product_ecosystems_json_object_instead_of_list():
    index = deepcopy(manager_module.load_index())
    index["product_ecosystems"] = {
        str(position): row
        for position, row in enumerate(index["product_ecosystems"])
    }

    assert _php_manager_status_error(index) == "ENGINE_PRODUCT_ECOSYSTEMS_MUST_BE_A_LIST"


def test_php_manager_rejects_product_row_json_array_instead_of_object():
    index = deepcopy(manager_module.load_index())
    index["product_ecosystems"][0] = ["not", "a", "product", "object"]

    assert _php_manager_status_error(index) == "ENGINE_PRODUCT_ROW_MUST_BE_AN_OBJECT:0"

def _php_validate_product_index_error(index_data):
    php = shutil.which("php")
    if php is None:
        pytest.skip("PHP CLI is not installed")

    manager_path = Path(__file__).resolve().with_name("manager.php")
    encoded_data = json.dumps(json.dumps(index_data))
    script = (
        f"require {json.dumps(str(manager_path))}; "
        f"$data = json_decode({encoded_data}, true, 512, JSON_THROW_ON_ERROR); "
        "try { GoogleEngineEcosystemManager::validateProductIndex($data); echo 'ACCEPTED'; } "
        "catch (Throwable $error) { echo $error->getMessage(); }"
    )
    result = subprocess.run(
        [php, "-r", script],
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout


def test_php_public_validator_rejects_associative_product_ecosystem_map():
    index = deepcopy(manager_module.load_index())
    index["product_ecosystems"] = {
        "not-a-list-entry": index["product_ecosystems"][0]
    }
    index["layer_package_count"] = 1
    index["canonical_core_product_count"] = 1
    index["supplemental_engine_namespace_count"] = 0

    assert _php_validate_product_index_error(index) == "ENGINE_PRODUCT_ECOSYSTEMS_MUST_BE_A_LIST"



def test_explicit_calendar_api_service_is_wired_to_engine_dispatch():
    class FakeCalendarAPI:
        def __init__(self):
            self.request_args = None

        def request(self, method, path, **kwargs):
            self.request_args = (method, path, kwargs)
            return {"items": [{"id": "event-1"}]}

    service = FakeCalendarAPI()
    token_calls = []
    manager = GoogleEngineEcosystemManager()
    registered = manager.register_api_adapters(
        calendar_service=service,
        calendar_access_token_provider=lambda: token_calls.append("called") or "offline-token",
    )

    assert "google.calendar" in registered
    engine = manager.get("google.calendar")
    assert engine.health()["status"] == "ADAPTER_CONFIGURED"
    assert engine.health()["live_connection_verified"] is False
    result = engine.execute(
        "list_events",
        {"calendar_id": "primary", "query": {"maxResults": 5}},
    )
    assert result == {"items": [{"id": "event-1"}]}
    assert token_calls == ["called"]
    assert service.request_args == (
        "GET",
        "/calendars/primary/events",
        {
            "access_token": "offline-token",
            "query": {"maxResults": 5},
            "body": None,
        },
    )


def test_calendar_adapter_encodes_resource_ids_and_routes_event_operations():
    class FakeCalendarAPI:
        def __init__(self):
            self.calls = []

        def request(self, method, path, **kwargs):
            self.calls.append((method, path, kwargs))
            return {"ok": True}

    service = FakeCalendarAPI()
    manager = GoogleEngineEcosystemManager()
    manager.register_api_adapters(
        calendar_service=service,
        calendar_access_token_provider=lambda: "offline-token",
    )
    engine = manager.get("google.calendar")

    engine.execute(
        "create_event",
        {"calendar_id": "team/calendar", "body": {"summary": "Review"}},
    )
    engine.execute(
        "get_event",
        {"calendar_id": "team/calendar", "event_id": "event/one"},
    )

    assert service.calls == [
        (
            "POST",
            "/calendars/team%2Fcalendar/events",
            {
                "access_token": "offline-token",
                "query": None,
                "body": {"summary": "Review"},
            },
        ),
        (
            "GET",
            "/calendars/team%2Fcalendar/events/event%2Fone",
            {
                "access_token": "offline-token",
                "query": None,
                "body": None,
            },
        ),
    ]


def test_calendar_adapter_validates_operations_and_requires_token_provider():
    class FakeCalendarAPI:
        def __init__(self):
            self.calls = 0

        def request(self, method, path, **kwargs):
            self.calls += 1
            return {}

    service = FakeCalendarAPI()
    manager = GoogleEngineEcosystemManager()
    try:
        manager.register_api_adapters(calendar_service=service)
    except ValueError as exc:
        assert str(exc) == "CALENDAR_ACCESS_TOKEN_PROVIDER_REQUIRED"
    else:
        raise AssertionError("Calendar registration must require a token provider")

    token_calls = []
    manager.register_api_adapters(
        calendar_service=service,
        calendar_access_token_provider=lambda: token_calls.append("called") or "offline-token",
    )
    engine = manager.get("google.calendar")

    invalid_calls = [
        ("unknown_operation", {"calendar_id": "primary"}),
        ("create_event", {"calendar_id": "primary", "body": []}),
        ("get_event", {"calendar_id": "primary", "event_id": ""}),
        ("list_events", {"calendar_id": "primary", "access_token": "untrusted"}),
    ]
    for operation, payload in invalid_calls:
        try:
            engine.execute(operation, payload)
        except (TypeError, ValueError):
            pass
        else:
            raise AssertionError("Invalid Calendar operation/payload must be rejected")

    assert service.calls == 0
    assert token_calls == []
    assert engine.health()["live_connection_verified"] is False
