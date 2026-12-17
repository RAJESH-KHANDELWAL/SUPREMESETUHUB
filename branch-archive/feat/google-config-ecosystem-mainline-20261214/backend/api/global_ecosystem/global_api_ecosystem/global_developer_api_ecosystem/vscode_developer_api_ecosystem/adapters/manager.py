"""adapters metadata manager for Visual Studio Code Developer API."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-VSCODE-ADAPTERS-API\",\"provider_id\":\"vscode\",\"module_id\":\"adapters\",\"layer\":\"API\",\"responsibility\":\"adapters integration contract metadata for Visual Studio Code; provider-specific endpoints and schemas require verification.\",\"implementation_status\":\"METADATA_ONLY\",\"integration_status\":\"NOT_CONFIGURED\",\"network_calls_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
