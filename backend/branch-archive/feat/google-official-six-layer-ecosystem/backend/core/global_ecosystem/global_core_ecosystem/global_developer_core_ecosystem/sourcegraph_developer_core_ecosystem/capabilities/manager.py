"""capabilities metadata manager for Sourcegraph Developer CORE."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-SOURCEGRAPH-CAPABILITIES-CORE\",\"provider_id\":\"sourcegraph\",\"module_id\":\"capabilities\",\"layer\":\"CORE\",\"responsibility\":\"capabilities metadata, contracts and policy boundaries for Sourcegraph.\",\"implementation_status\":\"METADATA_AND_CONTRACT_SCAFFOLD\",\"live_operations_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
