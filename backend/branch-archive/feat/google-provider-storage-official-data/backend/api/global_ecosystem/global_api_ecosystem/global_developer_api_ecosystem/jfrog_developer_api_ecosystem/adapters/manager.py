"""adapters metadata manager for JFrog Developer API."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-JFROG-ADAPTERS-API\",\"provider_id\":\"jfrog\",\"module_id\":\"adapters\",\"layer\":\"API\",\"responsibility\":\"adapters integration contract metadata for JFrog; provider-specific endpoints and schemas require verification.\",\"implementation_status\":\"METADATA_ONLY\",\"integration_status\":\"NOT_CONFIGURED\",\"network_calls_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
