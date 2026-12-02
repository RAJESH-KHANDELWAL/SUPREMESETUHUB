"""models metadata manager for IBM Cloud Developer Developer CORE."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-IBM-MODELS-CORE\",\"provider_id\":\"ibm\",\"module_id\":\"models\",\"layer\":\"CORE\",\"responsibility\":\"models metadata, contracts and policy boundaries for IBM Cloud Developer.\",\"implementation_status\":\"METADATA_AND_CONTRACT_SCAFFOLD\",\"live_operations_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
