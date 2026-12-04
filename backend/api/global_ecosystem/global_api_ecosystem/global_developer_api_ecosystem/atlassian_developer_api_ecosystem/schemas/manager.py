"""schemas metadata manager for Atlassian Developer Developer API."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-ATLASSIAN-SCHEMAS-API\",\"provider_id\":\"atlassian\",\"module_id\":\"schemas\",\"layer\":\"API\",\"responsibility\":\"schemas integration contract metadata for Atlassian Developer; provider-specific endpoints and schemas require verification.\",\"implementation_status\":\"METADATA_ONLY\",\"integration_status\":\"NOT_CONFIGURED\",\"network_calls_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
