"""services metadata manager for Bitbucket Developer CORE."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-BITBUCKET-SERVICES-CORE\",\"provider_id\":\"bitbucket\",\"module_id\":\"services\",\"layer\":\"CORE\",\"responsibility\":\"services metadata, contracts and policy boundaries for Bitbucket.\",\"implementation_status\":\"METADATA_AND_CONTRACT_SCAFFOLD\",\"live_operations_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
