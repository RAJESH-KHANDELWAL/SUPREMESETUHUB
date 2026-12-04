"""authentication metadata manager for HashiCorp Developer API."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-HASHICORP-AUTHENTICATION-API\",\"provider_id\":\"hashicorp\",\"module_id\":\"authentication\",\"layer\":\"API\",\"responsibility\":\"Authentication mechanism metadata; no OAuth flow or token exchange is enabled.\",\"implementation_status\":\"METADATA_ONLY\",\"integration_status\":\"NOT_CONFIGURED\",\"network_calls_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
