"""providers metadata manager for NVIDIA Developer Developer API."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-NVIDIA-PROVIDERS-API\",\"provider_id\":\"nvidia\",\"module_id\":\"providers\",\"layer\":\"API\",\"responsibility\":\"providers integration contract metadata for NVIDIA Developer; provider-specific endpoints and schemas require verification.\",\"implementation_status\":\"METADATA_ONLY\",\"integration_status\":\"NOT_CONFIGURED\",\"network_calls_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
