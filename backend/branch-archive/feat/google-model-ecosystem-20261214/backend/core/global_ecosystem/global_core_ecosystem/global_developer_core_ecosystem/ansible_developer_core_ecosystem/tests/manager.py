"""tests metadata manager for Ansible Developer CORE."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-ANSIBLE-TESTS-CORE\",\"provider_id\":\"ansible\",\"module_id\":\"tests\",\"layer\":\"CORE\",\"responsibility\":\"tests metadata, contracts and policy boundaries for Ansible.\",\"implementation_status\":\"METADATA_AND_CONTRACT_SCAFFOLD\",\"live_operations_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
