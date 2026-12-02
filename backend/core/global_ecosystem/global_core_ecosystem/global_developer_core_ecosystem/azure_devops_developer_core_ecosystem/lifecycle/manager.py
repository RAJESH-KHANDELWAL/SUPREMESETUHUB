"""lifecycle metadata manager for Azure DevOps Developer CORE."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-AZURE_DEVOPS-LIFECYCLE-CORE\",\"provider_id\":\"azure_devops\",\"module_id\":\"lifecycle\",\"layer\":\"CORE\",\"responsibility\":\"lifecycle metadata, contracts and policy boundaries for Azure DevOps.\",\"implementation_status\":\"METADATA_AND_CONTRACT_SCAFFOLD\",\"live_operations_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
