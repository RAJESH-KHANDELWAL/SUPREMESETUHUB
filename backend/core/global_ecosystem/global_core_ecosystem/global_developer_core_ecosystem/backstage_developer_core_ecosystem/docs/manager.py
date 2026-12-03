"""docs metadata manager for Backstage Developer CORE."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-BACKSTAGE-DOCS-CORE\",\"provider_id\":\"backstage\",\"module_id\":\"docs\",\"layer\":\"CORE\",\"responsibility\":\"docs metadata, contracts and policy boundaries for Backstage.\",\"implementation_status\":\"METADATA_AND_CONTRACT_SCAFFOLD\",\"live_operations_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
