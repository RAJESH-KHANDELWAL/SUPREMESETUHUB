"""endpoints metadata manager for Terraform Developer API."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-TERRAFORM-ENDPOINTS-API\",\"provider_id\":\"terraform\",\"module_id\":\"endpoints\",\"layer\":\"API\",\"responsibility\":\"endpoints integration contract metadata for Terraform; provider-specific endpoints and schemas require verification.\",\"implementation_status\":\"METADATA_ONLY\",\"integration_status\":\"NOT_CONFIGURED\",\"network_calls_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
