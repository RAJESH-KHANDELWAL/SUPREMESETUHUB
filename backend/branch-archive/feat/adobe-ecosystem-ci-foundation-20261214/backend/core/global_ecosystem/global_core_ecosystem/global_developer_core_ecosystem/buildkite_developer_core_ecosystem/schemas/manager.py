"""schemas metadata manager for Buildkite Developer CORE."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-BUILDKITE-SCHEMAS-CORE\",\"provider_id\":\"buildkite\",\"module_id\":\"schemas\",\"layer\":\"CORE\",\"responsibility\":\"schemas metadata, contracts and policy boundaries for Buildkite.\",\"implementation_status\":\"METADATA_AND_CONTRACT_SCAFFOLD\",\"live_operations_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
