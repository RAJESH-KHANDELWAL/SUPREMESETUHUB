"""authentication metadata manager for Sentry Developer CORE."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-SENTRY-AUTHENTICATION-CORE\",\"provider_id\":\"sentry\",\"module_id\":\"authentication\",\"layer\":\"CORE\",\"responsibility\":\"Authentication capability and identity metadata only; no credential exchange.\",\"implementation_status\":\"METADATA_AND_CONTRACT_SCAFFOLD\",\"live_operations_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
