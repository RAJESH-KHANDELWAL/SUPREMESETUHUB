from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem.contracts import TenantContext
from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem.policy import GoogleCorePolicyError
from backend.engine.global_ecosystem.global_engine_ecosystem.google_engine_ecosystem.pipeline import GoogleProviderPipeline
from backend.storage.global_ecosystem.global_storage_ecosystem.google_storage_ecosystem.runtime_store import SQLiteExecutionStore

def test_pipeline_executes_api_and_persists_tenant_scoped_lifecycle(tmp_path):
    store=SQLiteExecutionStore(tmp_path/"google.sqlite3")
    calls=[]
    pipeline=GoogleProviderPipeline(api_executor=lambda op,payload: calls.append((op,payload)) or {"items":2},storage=store)
    result=pipeline.execute(tenant=TenantContext("tenant-a","actor-a"),
        module={"module_id":"gmail","enabled":True,"capabilities":["READ_MESSAGES"]},
        capability="READ_MESSAGES",operation="messages.list",payload={"maxResults":2})
    assert result["success"] is True
    assert calls == [("messages.list",{"maxResults":2})]
    assert store.get_execution("tenant-a",result["execution_id"])["status"] == "SUCCEEDED"
    assert store.get_execution("tenant-b",result["execution_id"]) is None

def test_sensitive_operation_requires_explicit_authorization(tmp_path):
    pipeline=GoogleProviderPipeline(api_executor=lambda op,payload:{"ok":True},
        storage=SQLiteExecutionStore(tmp_path/"google.sqlite3"))
    try:
        pipeline.execute(tenant=TenantContext("tenant-a","actor-a"),
            module={"module_id":"gmail","enabled":True,"capabilities":["SEND_MESSAGES"]},
            capability="SEND_MESSAGES",operation="messages.send")
    except GoogleCorePolicyError as exc:
        assert str(exc) == "EXPLICIT_SENSITIVE_AUTHORIZATION_REQUIRED"
    else:
        raise AssertionError("Sensitive operation must require explicit authorization")

def test_api_failure_is_recorded_without_leaking_exception_message(tmp_path):
    store=SQLiteExecutionStore(tmp_path/"google.sqlite3")
    def fail(op,payload): raise RuntimeError("private provider response body")
    pipeline=GoogleProviderPipeline(api_executor=fail,storage=store)
    result=pipeline.execute(tenant=TenantContext("tenant-a","actor-a"),
        module={"module_id":"drive","enabled":True,"capabilities":["READ_FILES"]},
        capability="READ_FILES",operation="files.list")
    assert result["success"] is False
    assert result["error"] == "GOOGLE_API_OPERATION_FAILED"
    assert "private provider response body" not in str(result)
    assert store.get_execution("tenant-a",result["execution_id"])["status"] == "FAILED"
