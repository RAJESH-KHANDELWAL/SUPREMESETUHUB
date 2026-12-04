"""docs metadata manager for Atlassian Developer Developer CORE."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-ATLASSIAN-DOCS-CORE\",\"provider_id\":\"atlassian\",\"module_id\":\"docs\",\"layer\":\"CORE\",\"responsibility\":\"docs metadata, contracts and policy boundaries for Atlassian Developer.\",\"implementation_status\":\"METADATA_AND_CONTRACT_SCAFFOLD\",\"live_operations_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
