"""security metadata manager for Grafana Developer CORE."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-GRAFANA-SECURITY-CORE\",\"provider_id\":\"grafana\",\"module_id\":\"security\",\"layer\":\"CORE\",\"responsibility\":\"security metadata, contracts and policy boundaries for Grafana.\",\"implementation_status\":\"METADATA_AND_CONTRACT_SCAFFOLD\",\"live_operations_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
