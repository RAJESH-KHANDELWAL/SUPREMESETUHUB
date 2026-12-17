"""docs metadata manager for Visual Studio Code Developer CORE."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-VSCODE-DOCS-CORE\",\"provider_id\":\"vscode\",\"module_id\":\"docs\",\"layer\":\"CORE\",\"responsibility\":\"docs metadata, contracts and policy boundaries for Visual Studio Code.\",\"implementation_status\":\"METADATA_AND_CONTRACT_SCAFFOLD\",\"live_operations_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
