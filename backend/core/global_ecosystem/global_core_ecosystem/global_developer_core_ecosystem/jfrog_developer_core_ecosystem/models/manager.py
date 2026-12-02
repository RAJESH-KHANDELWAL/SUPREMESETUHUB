"""models metadata manager for JFrog Developer CORE."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-JFROG-MODELS-CORE\",\"provider_id\":\"jfrog\",\"module_id\":\"models\",\"layer\":\"CORE\",\"responsibility\":\"models metadata, contracts and policy boundaries for JFrog.\",\"implementation_status\":\"METADATA_AND_CONTRACT_SCAFFOLD\",\"live_operations_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
