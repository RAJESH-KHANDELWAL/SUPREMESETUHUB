"""events metadata manager for OpenTelemetry Developer CORE."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-OPENTELEMETRY-EVENTS-CORE\",\"provider_id\":\"opentelemetry\",\"module_id\":\"events\",\"layer\":\"CORE\",\"responsibility\":\"events metadata, contracts and policy boundaries for OpenTelemetry.\",\"implementation_status\":\"METADATA_AND_CONTRACT_SCAFFOLD\",\"live_operations_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
