"""models metadata manager for Oracle Cloud Infrastructure Developer CORE."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-ORACLE_CLOUD-MODELS-CORE\",\"provider_id\":\"oracle_cloud\",\"module_id\":\"models\",\"layer\":\"CORE\",\"responsibility\":\"models metadata, contracts and policy boundaries for Oracle Cloud Infrastructure.\",\"implementation_status\":\"METADATA_AND_CONTRACT_SCAFFOLD\",\"live_operations_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
