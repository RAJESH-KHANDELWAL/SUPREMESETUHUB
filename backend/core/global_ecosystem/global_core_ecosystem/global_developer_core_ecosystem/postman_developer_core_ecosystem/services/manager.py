"""services metadata manager for Postman Developer CORE."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-POSTMAN-SERVICES-CORE\",\"provider_id\":\"postman\",\"module_id\":\"services\",\"layer\":\"CORE\",\"responsibility\":\"services metadata, contracts and policy boundaries for Postman.\",\"implementation_status\":\"METADATA_AND_CONTRACT_SCAFFOLD\",\"live_operations_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
