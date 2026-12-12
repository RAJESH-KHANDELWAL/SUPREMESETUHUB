"""schemas metadata manager for AWS Developer Tools Developer CORE."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-AWS-SCHEMAS-CORE\",\"provider_id\":\"aws\",\"module_id\":\"schemas\",\"layer\":\"CORE\",\"responsibility\":\"schemas metadata, contracts and policy boundaries for AWS Developer Tools.\",\"implementation_status\":\"METADATA_AND_CONTRACT_SCAFFOLD\",\"live_operations_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
