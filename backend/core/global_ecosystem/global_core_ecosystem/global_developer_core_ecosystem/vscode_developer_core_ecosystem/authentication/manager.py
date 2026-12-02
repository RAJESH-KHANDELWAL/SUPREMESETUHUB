"""authentication metadata manager for Visual Studio Code Developer CORE."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-VSCODE-AUTHENTICATION-CORE\",\"provider_id\":\"vscode\",\"module_id\":\"authentication\",\"layer\":\"CORE\",\"responsibility\":\"Authentication capability and identity metadata only; no credential exchange.\",\"implementation_status\":\"METADATA_AND_CONTRACT_SCAFFOLD\",\"live_operations_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
