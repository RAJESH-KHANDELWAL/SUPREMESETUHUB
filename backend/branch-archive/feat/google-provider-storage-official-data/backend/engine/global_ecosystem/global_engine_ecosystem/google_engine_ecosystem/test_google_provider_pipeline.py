"""ENGINE-only tests for the injected Google provider pipeline.

The CORE policy and tenant contract are represented by test doubles here so
this package never imports a sibling layer, including from its test files.
"""
from dataclasses import dataclass

from backend.engine.global_ecosystem.global_engine_ecosystem.google_engine_ecosystem.pipeline import GoogleProviderPipeline


@dataclass(frozen=True)
class TenantContext:
    tenant_id: str
    actor_id: str


class FakeCorePolicy:
    @staticmethod
    def require_tenant_context(tenant):
        if not tenant.tenant_id or not tenant.actor_id:
            raise ValueError("TENANT_CONTEXT_REQUIRED")

    @staticmethod
    def validate_capability(module, capability):
        if not module.get("enabled") or capability not in module.get("capabilities", []):
            raise PermissionError("GOOGLE_CAPABILITY_NOT_ALLOWED")

    @staticmethod
    def classify_capability(capability):
        if capability in {"SEND_MESSAGES", "DELETE_FILES", "WRITE_FILES"}:
            return "SENSITIVE_REQUIRES_EXPLICIT_AUTHORIZATION"
        return "STANDARD"


class MemoryExecutionStore:
    """ENGINE test double; STORAGE implementation is tested in its own layer."""

    def __init__(self):
        self.records = {}

    def save_execution(self, record):
        self.records[(record["tenant_id"], record["execution_id"])] = dict(record)

    def get_execution(self, tenant_id, execution_id):
        return self.records.get((tenant_id, execution_id))


def test_pipeline_executes_api_and_persists_tenant_scoped_lifecycle():
    store = MemoryExecutionStore()
    calls = []
    pipeline = GoogleProviderPipeline(
        api_executor=lambda op, payload: calls.append((op, payload)) or {"items": 2},
        storage=store,
        policy=FakeCorePolicy,
    )
    result = pipeline.execute(
        tenant=TenantContext("tenant-a", "actor-a"),
        module={"module_id": "gmail", "enabled": True, "capabilities": ["READ_MESSAGES"]},
        capability="READ_MESSAGES",
        operation="messages.list",
        payload={"maxResults": 2},
    )
    assert result["success"] is True
    assert calls == [("messages.list", {"maxResults": 2})]
    assert store.get_execution("tenant-a", result["execution_id"])["status"] == "SUCCEEDED"
    assert store.get_execution("tenant-b", result["execution_id"]) is None


def test_sensitive_operation_requires_explicit_authorization():
    pipeline = GoogleProviderPipeline(
        api_executor=lambda op, payload: {"ok": True},
        storage=MemoryExecutionStore(),
        policy=FakeCorePolicy,
    )
    try:
        pipeline.execute(
            tenant=TenantContext("tenant-a", "actor-a"),
            module={"module_id": "gmail", "enabled": True, "capabilities": ["SEND_MESSAGES"]},
            capability="SEND_MESSAGES",
            operation="messages.send",
        )
    except PermissionError as exc:
        assert str(exc) == "EXPLICIT_SENSITIVE_AUTHORIZATION_REQUIRED"
    else:
        raise AssertionError("Sensitive operation must require explicit authorization")


def test_api_failure_is_recorded_without_leaking_exception_message():
    store = MemoryExecutionStore()

    def fail(op, payload):
        raise RuntimeError("private provider response body")

    pipeline = GoogleProviderPipeline(api_executor=fail, storage=store, policy=FakeCorePolicy)
    result = pipeline.execute(
        tenant=TenantContext("tenant-a", "actor-a"),
        module={"module_id": "drive", "enabled": True, "capabilities": ["READ_FILES"]},
        capability="READ_FILES",
        operation="files.list",
    )
    assert result["success"] is False
    assert result["error"] == "GOOGLE_API_OPERATION_FAILED"
    assert "private provider response body" not in str(result)
    assert store.get_execution("tenant-a", result["execution_id"])["status"] == "FAILED"
