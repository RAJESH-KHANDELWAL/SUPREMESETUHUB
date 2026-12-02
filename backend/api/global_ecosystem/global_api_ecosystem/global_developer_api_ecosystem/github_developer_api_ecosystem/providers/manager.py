"""providers metadata manager for GitHub Developer API."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-GITHUB-PROVIDERS-API\",\"provider_id\":\"github\",\"module_id\":\"providers\",\"layer\":\"API\",\"responsibility\":\"providers integration contract metadata for GitHub; provider-specific endpoints and schemas require verification.\",\"implementation_status\":\"METADATA_ONLY\",\"integration_status\":\"NOT_CONFIGURED\",\"network_calls_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
