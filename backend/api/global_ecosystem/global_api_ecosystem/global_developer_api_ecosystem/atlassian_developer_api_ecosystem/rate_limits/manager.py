"""rate_limits metadata manager for Atlassian Developer Developer API."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-ATLASSIAN-RATE_LIMITS-API\",\"provider_id\":\"atlassian\",\"module_id\":\"rate_limits\",\"layer\":\"API\",\"responsibility\":\"rate_limits integration contract metadata for Atlassian Developer; provider-specific endpoints and schemas require verification.\",\"implementation_status\":\"METADATA_ONLY\",\"integration_status\":\"NOT_CONFIGURED\",\"network_calls_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
