"""providers metadata manager for Prometheus Developer API."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-PROMETHEUS-PROVIDERS-API\",\"provider_id\":\"prometheus\",\"module_id\":\"providers\",\"layer\":\"API\",\"responsibility\":\"providers integration contract metadata for Prometheus; provider-specific endpoints and schemas require verification.\",\"implementation_status\":\"METADATA_ONLY\",\"integration_status\":\"NOT_CONFIGURED\",\"network_calls_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
