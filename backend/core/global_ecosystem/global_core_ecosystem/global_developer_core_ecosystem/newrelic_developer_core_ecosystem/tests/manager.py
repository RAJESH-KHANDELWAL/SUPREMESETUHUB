"""tests metadata manager for New Relic Developer CORE."""
import json
MODULE=json.loads("{\"schema_version\":\"1.0.0\",\"ecosystem_id\":\"GLOBAL-DEVELOPER-NEWRELIC-TESTS-CORE\",\"provider_id\":\"newrelic\",\"module_id\":\"tests\",\"layer\":\"CORE\",\"responsibility\":\"tests metadata, contracts and policy boundaries for New Relic.\",\"implementation_status\":\"METADATA_AND_CONTRACT_SCAFFOLD\",\"live_operations_enabled\":false}")
def get_module_metadata(): return dict(MODULE)
